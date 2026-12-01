# -*- coding: utf-8 -*-
"""grep_files 工具：目录内文本内容搜索（字面含 | 分隔 / 正则）。"""
from __future__ import annotations

import os
import re
from pathlib import Path
from typing import Any, Dict, Iterator, List, Optional, Tuple

from agent.capabilities.builtin.scan_scope import ScanScope, scope
from agent.capabilities.registry import ToolPlugin
from agent.core.error_report import report_error

DEFAULT_LIMIT = 200
_BINARY_SNIFF = b"\x00"
#: 判二进制只读头部这么多字节。读完全篇再判，等于让每个大文件白读一遍。
_SNIFF_BYTES = 8192
#: 超过这个大小不读：压缩库与覆盖率数据库都在这一档，内容也不适合逐行回传。
MAX_FILE_BYTES = 1_000_000
#: 命中行回传上限。压缩库一行能有三十万字符，原样回去会把上下文噎住。
MAX_LINE_CHARS = 500


def _iter_text_files(root: Path, scan: ScanScope,
                     skipped: Optional[Dict[str, int]] = None
                     ) -> Iterator[Tuple[Path, str]]:
    """遍历 root 下文本文件，产出 (path, text)；坏文件、二进制与超大文件不产出。

    `scan` 里的目录整枝剪掉：不进入、不读、不逐文件产出 ——
    这些目录下动辄成千上万文件，逐个过滤等于让「跳过」也付出全量遍历的代价。
    `skipped` 传入字典时累计剪掉的目录数与超大文件数，供回执如实说明。

    顺序是 stat → 探头部 → 读全文：先比大小，超大文件连头部都不读；
    再探头部判二进制，NUL 在头一段就能判出，不必读完整篇。
    """
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames.sort()
        base = Path(dirpath)
        kept = [name for name in dirnames if not scan.skip_dir(base, name)]
        if skipped is not None:
            skipped["dirs"] = skipped.get("dirs", 0) + (len(dirnames) - len(kept))
        dirnames[:] = kept
        for name in sorted(filenames):
            p = Path(dirpath) / name
            try:
                if p.stat().st_size > MAX_FILE_BYTES:
                    if skipped is not None:
                        skipped["big"] = skipped.get("big", 0) + 1
                    continue
                with p.open("rb") as handle:
                    head = handle.read(_SNIFF_BYTES)
            except OSError as exc:
                report_error("agent.capabilities.builtin.grep_files._iter_text_files", exc)
                continue
            if _BINARY_SNIFF in head:
                continue
            try:
                text = p.read_text(encoding="utf-8", errors="replace")
            except OSError as exc:
                report_error("agent.capabilities.builtin.grep_files._iter_text_files", exc)
                continue
            yield p, text


def _compile_pattern(pattern: str, regex: bool, ignore_case: bool):
    """构建匹配器：正则，或字面（| 为 OR 分隔）；无效返回 None。"""
    flags = re.IGNORECASE if ignore_case else 0
    if regex:
        return re.compile(pattern, flags)
    parts = [re.escape(x.strip()) for x in pattern.split("|") if x.strip()]
    if not parts:
        return None
    return re.compile("|".join(parts), flags)


class GrepFilesTool(ToolPlugin):
    """在目录内搜索文本内容。"""

    name = "grep_files"
    label = "目录快速搜索"
    icon = "🔎"
    description = (
        "在目录中快速搜索文本，返回路径、行号和命中内容。"
        "默认剪掉 .git/、__pycache__/ 与当前进程根目录下的 data/；"
        "要连它们一起搜时传 include_derived=true。"
        "不支持上下文、gitignore 和编码嗅探；单文件用 find_in_file 或 regex_locate，需要上下文用 file_search。"
        "超过 1 MB 的文件不读，命中行超过 500 字符会截断。"
    )
    parameters = {
        "path": {"type": "string", "description": "搜索根目录，必须是目录；默认 ."},
        "pattern": {"type": "string", "description": "字面模式（| 为 OR）或正则"},
        "regex": {"type": "boolean", "description": "true 按正则；默认 false 字面"},
        "ignore_case": {"type": "boolean", "description": "忽略大小写"},
        "exclude": {
            "type": "array",
            "description": "排除的目录名，按路径段全等",
        },
        "include_derived": {
            "type": "boolean",
            "description": "包含 .git/、__pycache__/、进程根 data/；默认 false",
        },
        "limit": {"type": "integer", "description": "结果上限，默认 200"},
    }

    def execute(self, arguments: Dict[str, Any]) -> Dict[str, Any]:
        pattern = str(arguments.get("pattern") or "")
        if not pattern:
            raise ValueError("缺少 pattern")
        raw_path = str(arguments.get("path") or ".")
        root = Path(raw_path).resolve()
        if not root.exists():
            # 报已解析的绝对路径就够：它既指出看到了哪里，也隐式说明了相对路径怎么解析。
            raise ValueError(f"path 不存在：{root}")
        if not root.is_dir():
            # 不回显绝对路径：模型刚传的 path 还在它自己的上下文里，再贴一遍只是重复。
            raise ValueError(
                "path 是文件，本工具只搜目录。"
                "单文件请用 regex_locate 查全部命中，或用 find_in_file 定位第 N 处。"
            )
        matcher = _compile_pattern(
            pattern, bool(arguments.get("regex")), bool(arguments.get("ignore_case"))
        )
        if matcher is None:
            raise ValueError(
                "pattern 无效：字面模式下 | 分隔后没有非空段。"
                "给一个非空 pattern；搜正则时传 regex=true。"
            )
        limit = int(arguments.get("limit") or DEFAULT_LIMIT)
        include_derived = bool(arguments.get("include_derived", False))
        raw_exclude = arguments.get("exclude")
        exclude = (
            [str(x).strip() for x in raw_exclude if str(x).strip()]
            if isinstance(raw_exclude, list) else []
        )
        skipped: Dict[str, int] = {}
        matches: List[Dict[str, Any]] = []
        truncated = False
        for file_path, text in _iter_text_files(
                root, scope(root, include_derived, exclude), skipped):
            rel = str(file_path.relative_to(root)).replace("\\", "/")
            for lineno, line in enumerate(text.splitlines(), 1):
                if not matcher.search(line):
                    continue
                if len(matches) >= limit:
                    truncated = True
                    break
                matches.append({
                    "file": rel,
                    "line": lineno,
                    "text": (line if len(line) <= MAX_LINE_CHARS
                             else line[:MAX_LINE_CHARS] + " …"),
                })
            if truncated:
                break
        return {
            "pattern": pattern,
            "root": str(root),
            "matches": matches,
            "count": len(matches),
            "truncated": truncated,
            "skipped_derived_dirs": int(skipped.get("dirs", 0)),
            "skipped_big_files": int(skipped.get("big", 0)),
            "exclude": exclude,
            "include_derived": include_derived,
        }


def build() -> GrepFilesTool:
    """构造 grep_files 插件。"""
    return GrepFilesTool()
