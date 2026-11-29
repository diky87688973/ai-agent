# -*- coding: utf-8 -*-
"""合成参数的唯一来源守卫。

同一个参数在契约默认值、provider 默认值、音色工作台基准、设置页各写一份时，改一处
不会通知另一处：配置里写 3，实际发出去的却是 1，本地引擎会因此吞掉句尾。这里把四处
钉在 `plugins/tts/config.py` 的常量上，任何一个地方再长出第二份数就红。
"""
from __future__ import annotations

import json
import unittest
import urllib.parse
from pathlib import Path
from unittest import mock

from agent.common.tts_contract import TTSRequest
from plugins.tts import breeze_provider, schema
from plugins.tts.breeze_provider import BreezeProvider
from plugins.tts.config import (
    DEFAULT_CFG_SCALE,
    DEFAULT_TEMPERATURE,
    DEFAULT_TOP_K,
    MAX_CFG,
    MAX_TEMPERATURE,
    MAX_TOP_K,
    MIN_CFG,
    MIN_TEMPERATURE,
    MIN_TOP_K,
)

_PLUGIN_DIR = Path(__file__).resolve().parent.parent / "plugins" / "tts"


class _FakeSupervisor:
    def missing_reason(self) -> str:
        return ""

    def ensure_ready(self) -> str:
        return "http://127.0.0.1:18137"


class _Response:
    headers = {"X-Sample-Rate": "24000"}

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False

    def read(self) -> bytes:
        return b"\x00\x00" * 240


class _CapturingOpener:
    """拦住本地服务的请求，留下实际发出去的字段。"""

    def __init__(self) -> None:
        self.bodies = []

    def open(self, request, timeout=None):
        self.bodies.append(request.data)
        return _Response()


def _provider() -> BreezeProvider:
    return BreezeProvider(
        supervisor=_FakeSupervisor(),
        voice_desc="一位温柔清晰的年轻女性",
        cfg_scale=DEFAULT_CFG_SCALE,
        temperature=DEFAULT_TEMPERATURE,
        top_k=DEFAULT_TOP_K,
    )


class RequestDefaultTest(unittest.TestCase):
    def test_unset_means_take_provider_value(self) -> None:
        request = TTSRequest(text="一句话。")
        self.assertEqual(request.cfg_scale, 0.0)
        self.assertEqual(request.temperature, 0.0)
        self.assertEqual(request.top_k, 0)

    def test_explicit_one_still_means_guidance_off(self) -> None:
        self.assertEqual(TTSRequest(text="一句话。", cfg_scale=1.0).cfg_scale, 1.0)


class ProviderFieldsTest(unittest.TestCase):
    """请求不带采样参数时，真正发出去的必须就是配置值。"""

    def _sent(self, request: TTSRequest) -> dict:
        opener = _CapturingOpener()
        with mock.patch.object(breeze_provider, "_NO_PROXY", opener):
            _provider().synthesize(request)
        return urllib.parse.parse_qs(opener.bodies[0].decode("utf-8"))

    def test_configured_values_reach_engine(self) -> None:
        fields = self._sent(TTSRequest(text="一句话。"))
        self.assertEqual(fields["cfg_scale"], [f"{DEFAULT_CFG_SCALE:g}"])
        self.assertEqual(fields["temperature"], [f"{DEFAULT_TEMPERATURE:g}"])
        self.assertEqual(fields["top_k"], [str(DEFAULT_TOP_K)])

    def test_request_override_wins(self) -> None:
        fields = self._sent(TTSRequest(text="一句话。", cfg_scale=1.0))
        self.assertEqual(fields["cfg_scale"], ["1"])

    def test_sampling_parameters_are_required(self) -> None:
        with self.assertRaises(TypeError):
            BreezeProvider(supervisor=_FakeSupervisor(), voice_desc="一位温柔清晰的年轻女性")


class SchemaSourceTest(unittest.TestCase):
    def test_base_params_come_from_config(self) -> None:
        self.assertEqual(schema.BASE_PARAMS["cfg_scale"], DEFAULT_CFG_SCALE)
        self.assertEqual(schema.BASE_PARAMS["temperature"], DEFAULT_TEMPERATURE)
        self.assertEqual(schema.BASE_PARAMS["top_k"], float(DEFAULT_TOP_K))

    def test_limits_come_from_config(self) -> None:
        self.assertEqual(schema.PARAM_LIMITS["cfg_scale"], (MIN_CFG, MAX_CFG))
        self.assertEqual(
            schema.PARAM_LIMITS["temperature"], (MIN_TEMPERATURE, MAX_TEMPERATURE)
        )
        self.assertEqual(schema.PARAM_LIMITS["top_k"], (float(MIN_TOP_K), float(MAX_TOP_K)))


class SettingsSchemaTest(unittest.TestCase):
    def test_no_default_literals(self) -> None:
        data = json.loads(
            (_PLUGIN_DIR / "settings-schema.json").read_text(encoding="utf-8")
        )
        offenders = [field["key"] for field in data["fields"] if "default" in field]
        self.assertEqual(
            offenders, [], "设置页自带默认值会与 config 常量分叉，值只能来自 ini 与常量"
        )


if __name__ == "__main__":
    unittest.main()
