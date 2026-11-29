# 单元测试用例清单

共 **2865** 个用例（`python -m unittest discover -s tests -p "test_*.py"`）。

按测试文件分组；「测试目标」优先取方法 docstring，无则结合类 docstring 与方法名，再否则仅由方法名转写。

本文件是生成的可读测试目录，不是事实源；事实源是 `tests/`。
由 `python scripts/gen_unit_tests_md.py` 生成；`--check` 在 CI 里校验是否漂移，直接改动会被下一次生成覆盖。

## 目录

1. [test_ai_cosplay_plugin.py](#test_ai_cosplay_pluginpy)（4）
2. [test_ai_cosplay_runtime.py](#test_ai_cosplay_runtimepy)（24）
3. [test_ai_cosplay_text.py](#test_ai_cosplay_textpy)（31）
4. [test_anthropic_provider.py](#test_anthropic_providerpy)（30）
5. [test_app_context.py](#test_app_contextpy)（11）
6. [test_app_context_wiring.py](#test_app_context_wiringpy)（15）
7. [test_architecture_hygiene.py](#test_architecture_hygienepy)（21）
8. [test_artifact_lock.py](#test_artifact_lockpy)（16）
9. [test_attachments_autonomy.py](#test_attachments_autonomypy)（21）
10. [test_auth_security.py](#test_auth_securitypy)（7）
11. [test_backend_slot_table.py](#test_backend_slot_tablepy)（2）
12. [test_background_tasks.py](#test_background_taskspy)（19）
13. [test_base_settings_plugin.py](#test_base_settings_pluginpy)（6）
14. [test_batch_f_tools.py](#test_batch_f_toolspy)（26）
15. [test_catalog.py](#test_catalogpy)（8）
16. [test_chat_layout_browser.py](#test_chat_layout_browserpy)（2）
17. [test_check_slots.py](#test_check_slotspy)（25）
18. [test_classic_adapter.py](#test_classic_adapterpy)（112）
19. [test_cli_shell.py](#test_cli_shellpy)（21）
20. [test_command_output_encoding.py](#test_command_output_encodingpy)（5）
21. [test_command_tools.py](#test_command_toolspy)（34）
22. [test_compaction_prefix.py](#test_compaction_prefixpy)（3）
23. [test_compaction_retention.py](#test_compaction_retentionpy)（4）
24. [test_compaction_slots.py](#test_compaction_slotspy)（3）
25. [test_concurrency.py](#test_concurrencypy)（12）
26. [test_config_values.py](#test_config_valuespy)（2）
27. [test_context_assembly.py](#test_context_assemblypy)（189）
28. [test_context_config_wiring.py](#test_context_config_wiringpy)（4）
29. [test_context_dump.py](#test_context_dumppy)（3）
30. [test_context_dump_skill.py](#test_context_dump_skillpy)（1）
31. [test_context_hooks.py](#test_context_hookspy)（3）
32. [test_context_pipeline.py](#test_context_pipelinepy)（18）
33. [test_context_plumbing.py](#test_context_plumbingpy)（5）
34. [test_context_source_slots.py](#test_context_source_slotspy)（5）
35. [test_context_splice.py](#test_context_splicepy)（6）
36. [test_context_token_ratio.py](#test_context_token_ratiopy)（8）
37. [test_conversation_queue.py](#test_conversation_queuepy)（6）
38. [test_core.py](#test_corepy)（58）
39. [test_coverage_edges.py](#test_coverage_edgespy)（31）
40. [test_coverage_gaps.py](#test_coverage_gapspy)（10）
41. [test_ctx_capabilities.py](#test_ctx_capabilitiespy)（8）
42. [test_display_assets.py](#test_display_assetspy)（3）
43. [test_display_extension.py](#test_display_extensionpy)（2）
44. [test_edited_files.py](#test_edited_filespy)（1）
45. [test_engineering_gates.py](#test_engineering_gatespy)（4）
46. [test_entry_layer.py](#test_entry_layerpy)（19）
47. [test_environment_info.py](#test_environment_infopy)（1）
48. [test_error_log.py](#test_error_logpy)（8）
49. [test_event_bus.py](#test_event_buspy)（9）
50. [test_executor_registry.py](#test_executor_registrypy)（4）
51. [test_fact_compat.py](#test_fact_compatpy)（7）
52. [test_file_responses.py](#test_file_responsespy)（4）
53. [test_file_safety.py](#test_file_safetypy)（24）
54. [test_file_size_format.py](#test_file_size_formatpy)（4）
55. [test_four_step_gate.py](#test_four_step_gatepy)（10）
56. [test_frame_shape_align.py](#test_frame_shape_alignpy)（6）
57. [test_frozen_data_root.py](#test_frozen_data_rootpy)（3）
58. [test_gate_negative.py](#test_gate_negativepy)（74）
59. [test_goal_runner.py](#test_goal_runnerpy)（8）
60. [test_gui_launcher.py](#test_gui_launcherpy)（12）
61. [test_history_page.py](#test_history_pagepy)（17）
62. [test_host_service_slots.py](#test_host_service_slotspy)（2）
63. [test_http_mounts.py](#test_http_mountspy)（4）
64. [test_http_pool.py](#test_http_poolpy)（15）
65. [test_http_pool_concurrency.py](#test_http_pool_concurrencypy)（4）
66. [test_http_route_slots.py](#test_http_route_slotspy)（5）
67. [test_http_transport.py](#test_http_transportpy)（13）
68. [test_http_wire.py](#test_http_wirepy)（5）
69. [test_http_worker.py](#test_http_workerpy)（5）
70. [test_image_embed.py](#test_image_embedpy)（10）
71. [test_image_tool.py](#test_image_toolpy)（28）
72. [test_image_turns.py](#test_image_turnspy)（23）
73. [test_import_graph.py](#test_import_graphpy)（5）
74. [test_invest_tools.py](#test_invest_toolspy)（28）
75. [test_kb_plugin.py](#test_kb_pluginpy)（50）
76. [test_layout_min_width.py](#test_layout_min_widthpy)（2）
77. [test_media_http.py](#test_media_httppy)（7）
78. [test_media_viewer_ui.py](#test_media_viewer_uipy)（5）
79. [test_mode_note.py](#test_mode_notepy)（13）
80. [test_model_catalog.py](#test_model_catalogpy)（21）
81. [test_model_degeneration.py](#test_model_degenerationpy)（8）
82. [test_model_provider.py](#test_model_providerpy)（41）
83. [test_model_retry.py](#test_model_retrypy)（5）
84. [test_model_window.py](#test_model_windowpy)（14）
85. [test_multi_model_plugin.py](#test_multi_model_pluginpy)（31）
86. [test_path_registry.py](#test_path_registrypy)（2）
87. [test_plugin_assembly.py](#test_plugin_assemblypy)（5）
88. [test_plugin_asset_delivery.py](#test_plugin_asset_deliverypy)（13）
89. [test_plugin_contributions.py](#test_plugin_contributionspy)（19）
90. [test_plugin_disable_cascade.py](#test_plugin_disable_cascadepy)（6）
91. [test_plugin_editor.py](#test_plugin_editorpy)（4）
92. [test_plugin_events.py](#test_plugin_eventspy)（3）
93. [test_plugin_factory_origin.py](#test_plugin_factory_originpy)（8）
94. [test_plugin_hotplug.py](#test_plugin_hotplugpy)（16）
95. [test_plugin_http.py](#test_plugin_httppy)（17）
96. [test_plugin_slot_factories.py](#test_plugin_slot_factoriespy)（5）
97. [test_plugin_ui_files.py](#test_plugin_ui_filespy)（2）
98. [test_plugins.py](#test_pluginspy)（24）
99. [test_port_cleanup.py](#test_port_cleanuppy)（4）
100. [test_present_tool.py](#test_present_toolpy)（2）
101. [test_process_guard.py](#test_process_guardpy)（3）
102. [test_prompt_artifact_section.py](#test_prompt_artifact_sectionpy)（4）
103. [test_prompt_sections.py](#test_prompt_sectionspy)（2）
104. [test_prompt_slot.py](#test_prompt_slotpy)（1）
105. [test_prompt_tail.py](#test_prompt_tailpy)（5）
106. [test_protocol_contract.py](#test_protocol_contractpy)（13）
107. [test_provider_meta.py](#test_provider_metapy)（8）
108. [test_provider_router.py](#test_provider_routerpy)（14）
109. [test_quality_pipeline.py](#test_quality_pipelinepy)（19）
110. [test_queue_runner.py](#test_queue_runnerpy)（11）
111. [test_queued_input.py](#test_queued_inputpy)（4）
112. [test_readonly_tools.py](#test_readonly_toolspy)（33）
113. [test_renderer_path_contract.py](#test_renderer_path_contractpy)（6）
114. [test_router_slot.py](#test_router_slotpy)（1）
115. [test_rules_plugin.py](#test_rules_pluginpy)（12）
116. [test_run_registry.py](#test_run_registrypy)（17）
117. [test_scan_js_events.py](#test_scan_js_eventspy)（54）
118. [test_scan_scope.py](#test_scan_scopepy)（16）
119. [test_session_context.py](#test_session_contextpy)（22）
120. [test_session_seq.py](#test_session_seqpy)（28）
121. [test_session_store.py](#test_session_storepy)（17）
122. [test_session_tools.py](#test_session_toolspy)（17）
123. [test_settings_panel.py](#test_settings_panelpy)（19）
124. [test_settings_registry.py](#test_settings_registrypy)（5）
125. [test_silent_except_gate.py](#test_silent_except_gatepy)（10）
126. [test_slot_binder.py](#test_slot_binderpy)（7）
127. [test_slot_loader.py](#test_slot_loaderpy)（65）
128. [test_slot_merge.py](#test_slot_mergepy)（61）
129. [test_slot_registry.py](#test_slot_registrypy)（13）
130. [test_slot_replaceable.py](#test_slot_replaceablepy)（20）
131. [test_slot_snapshot.py](#test_slot_snapshotpy)（37）
132. [test_slot_two_roots.py](#test_slot_two_rootspy)（6）
133. [test_source_snapshot.py](#test_source_snapshotpy)（10）
134. [test_standards_manifest.py](#test_standards_manifestpy)（3）
135. [test_startup_encoding.py](#test_startup_encodingpy)（2）
136. [test_stop_operations.py](#test_stop_operationspy)（10）
137. [test_stop_ui.py](#test_stop_uipy)（4）
138. [test_stream_control.py](#test_stream_controlpy)（9）
139. [test_subagent.py](#test_subagentpy)（21）
140. [test_task_tools.py](#test_task_toolspy)（28）
141. [test_theme_style_plugin.py](#test_theme_style_pluginpy)（4）
142. [test_thread_context.py](#test_thread_contextpy)（1）
143. [test_todo_context_prompt.py](#test_todo_context_promptpy)（23）
144. [test_tool_arguments.py](#test_tool_argumentspy)（5）
145. [test_tool_pairing.py](#test_tool_pairingpy)（15）
146. [test_tool_pipeline_slot.py](#test_tool_pipeline_slotpy)（1）
147. [test_tool_registry.py](#test_tool_registrypy)（17）
148. [test_tool_resume.py](#test_tool_resumepy)（3）
149. [test_tool_session_gate.py](#test_tool_session_gatepy)（1）
150. [test_top_level_services.py](#test_top_level_servicespy)（2）
151. [test_tts_config.py](#test_tts_configpy)（19）
152. [test_tts_degraded.py](#test_tts_degradedpy)（7）
153. [test_tts_endpoints.py](#test_tts_endpointspy)（10）
154. [test_tts_guidance.py](#test_tts_guidancepy)（10）
155. [test_tts_pinyin.py](#test_tts_pinyinpy)（2）
156. [test_tts_provider.py](#test_tts_providerpy)（17）
157. [test_tts_provider_errors.py](#test_tts_provider_errorspy)（6）
158. [test_tts_schema.py](#test_tts_schemapy)（15）
159. [test_tts_service.py](#test_tts_servicepy)（7）
160. [test_tts_single_source.py](#test_tts_single_sourcepy)（8）
161. [test_tts_voice_lab_config.py](#test_tts_voice_lab_configpy)（4）
162. [test_ui_registry.py](#test_ui_registrypy)（7）
163. [test_update.py](#test_updatepy)（26）
164. [test_update_processes.py](#test_update_processespy)（3）
165. [test_update_transaction.py](#test_update_transactionpy)（7）
166. [test_usage_metrics.py](#test_usage_metricspy)（7）
167. [test_version_stamp.py](#test_version_stamppy)（4）
168. [test_visual_app_integration.py](#test_visual_app_integrationpy)（1）
169. [test_visual_context_integration.py](#test_visual_context_integrationpy)（2）
170. [test_visual_operator.py](#test_visual_operatorpy)（164）
171. [test_visual_operator_2.py](#test_visual_operator_2py)（47）
172. [test_visualization.py](#test_visualizationpy)（8）
173. [test_visualization_browser.py](#test_visualization_browserpy)（7）
174. [test_visualization_browser_extra.py](#test_visualization_browser_extrapy)（4）
175. [test_visualization_extra.py](#test_visualization_extrapy)（5）
176. [test_visualization_renderers.py](#test_visualization_rendererspy)（3）
177. [test_wake_isolation.py](#test_wake_isolationpy)（3）
178. [test_wake_scheduler.py](#test_wake_schedulerpy)（16）
179. [test_web_auth.py](#test_web_authpy)（26）
180. [test_web_frontend.py](#test_web_frontendpy)（6）
181. [test_web_shell.py](#test_web_shellpy)（65）
182. [test_web_ui_config.py](#test_web_ui_configpy)（24）
183. [test_window_chrome_ui.py](#test_window_chrome_uipy)（2）
184. [test_window_ops.py](#test_window_opspy)（39）
185. [test_write_gate.py](#test_write_gatepy)（22）
186. [test_write_path_keys_lifecycle.py](#test_write_path_keys_lifecyclepy)（4）
187. [test_write_path_tools.py](#test_write_path_toolspy)（36）

## test_ai_cosplay_plugin.py

共 4 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `AICosplayAppTest` | `test_loaded_wiring` | 覆盖「A class whose instances are single test cases」：loaded wiring |
| 2 | `AICosplayAppTest` | `test_publisher_tracks_connections` | 覆盖「A class whose instances are single test cases」：publisher tracks connections |
| 3 | `AICosplayAppTest` | `test_unload_clears_everything` | 覆盖「A class whose instances are single test cases」：unload clears everything |
| 4 | `AICosplayAppTest` | `test_voice_directive_is_in_request_tail` | 覆盖「A class whose instances are single test cases」：voice directive is in request tail |

## test_ai_cosplay_runtime.py

共 24 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `RuntimeTest` | `test_dispose_publishes_stop_and_blocks_enqueue` | 覆盖「A class whose instances are single test cases」：dispose publishes stop and blocks enqueue |
| 2 | `RuntimeTest` | `test_enqueue_after_dispose_reports_engine_unavailable` | worker 已停止时入队必须抛可读的引擎异常。 |
| 3 | `RuntimeTest` | `test_no_sse_stops_worker` | 覆盖「A class whose instances are single test cases」：no sse stops worker |
| 4 | `RuntimeTest` | `test_playback_wait_timeout_and_cancel` | 覆盖「A class whose instances are single test cases」：playback wait timeout and cancel |
| 5 | `RuntimeTest` | `test_publish_in_order_and_base64` | 覆盖「A class whose instances are single test cases」：publish in order and base64 |
| 6 | `RuntimeTest` | `test_queue_full_rejects_whole_batch` | 覆盖「A class whose instances are single test cases」：queue full rejects whole batch |
| 7 | `RuntimeTest` | `test_stop_clears_queue_and_publishes_stop` | 覆盖「A class whose instances are single test cases」：stop clears queue and publishes stop |
| 8 | `RuntimeTest` | `test_synthesis_failure_is_isolated` | 覆盖「A class whose instances are single test cases」：synthesis failure is isolated |
| 9 | `SlotFactoryTest` | `test_config_and_status_routes` | 覆盖「旧 `register` 已删：改为工厂产出的形状 + 片段声明的节点」：config and status routes |
| 10 | `SlotFactoryTest` | `test_factories_produce_tool_routes_and_panel_props` | 覆盖「旧 `register` 已删：改为工厂产出的形状 + 片段声明的节点」：factories produce tool routes and panel props |
| 11 | `SlotFactoryTest` | `test_halted_turn_keeps_speech_playing` | 模型失败、护栏触顶走 halted：已合成语音不得被停。 |
| 12 | `SlotFactoryTest` | `test_stopped_turn_still_stops_speech` | 用户主动停止（stopped）仍要清空语音。 |
| 13 | `ToolTest` | `test_disconnected_publisher_fails` | 覆盖「A class whose instances are single test cases」：disconnected publisher fails |
| 14 | `ToolTest` | `test_invalid_message_fails_before_enqueue` | 覆盖「A class whose instances are single test cases」：invalid message fails before enqueue |
| 15 | `ToolTest` | `test_missing_provider_fails` | 覆盖「A class whose instances are single test cases」：missing provider fails |
| 16 | `ToolTest` | `test_missing_publisher_fails` | 覆盖「A class whose instances are single test cases」：missing publisher fails |
| 17 | `ToolTest` | `test_pipeline_envelope` | 覆盖「A class whose instances are single test cases」：pipeline envelope |
| 18 | `ToolTest` | `test_plain_text_is_sent_without_annotation` | 覆盖「A class whose instances are single test cases」：plain text is sent without annotation |
| 19 | `ToolTest` | `test_success_enqueues_segments` | 覆盖「A class whose instances are single test cases」：success enqueues segments |
| 20 | `ToolTest` | `test_sync_playback_releases_on_stop` | 覆盖「A class whose instances are single test cases」：sync playback releases on stop |
| 21 | `ToolTest` | `test_sync_playback_times_out_without_ack` | 覆盖「A class whose instances are single test cases」：sync playback times out without ack |
| 22 | `ToolTest` | `test_sync_playback_waits_for_frontend_ack` | 覆盖「A class whose instances are single test cases」：sync playback waits for frontend ack |
| 23 | `ToolTest` | `test_sync_synthesis_failure_is_not_reported_as_playback_failure` | 覆盖「A class whose instances are single test cases」：sync synthesis failure is not reported as playback failure |
| 24 | `ToolTest` | `test_tool_contract` | 覆盖「A class whose instances are single test cases」：tool contract |

## test_ai_cosplay_text.py

共 31 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ConfigTest` | `test_bad_bool_raises` | 开关只认 0 或 1：其他写法是配置错误，不是可回退的警告。 |
| 2 | `ConfigTest` | `test_empty_voice_fails` | 覆盖「A class whose instances are single test cases」：empty voice fails |
| 3 | `ConfigTest` | `test_missing_file_uses_defaults` | 覆盖「A class whose instances are single test cases」：missing file uses defaults |
| 4 | `ConfigTest` | `test_values_and_limits` | 覆盖「A class whose instances are single test cases」：values and limits |
| 5 | `SpeechTextTest` | `test_bracket_and_book_title_quotes_are_dropped` | 各种引号都不发音：合成前统一清掉，不靠逐个列举。 |
| 6 | `SpeechTextTest` | `test_dates_and_identifiers_are_not_math` | 覆盖「A class whose instances are single test cases」：dates and identifiers are not math |
| 7 | `SpeechTextTest` | `test_math` | 覆盖「A class whose instances are single test cases」：math |
| 8 | `SpeechTextTest` | `test_non_speakable_symbols_are_dropped` | 覆盖「A class whose instances are single test cases」：non speakable symbols are dropped |
| 9 | `SpeechTextTest` | `test_percent` | 覆盖「A class whose instances are single test cases」：percent |
| 10 | `SpeechTextTest` | `test_quotes_and_apostrophes` | 覆盖「A class whose instances are single test cases」：quotes and apostrophes |
| 11 | `SpeechTextTest` | `test_thousands_separator_removed` | 覆盖「A class whose instances are single test cases」：thousands separator removed |
| 12 | `SplitTest` | `test_chinese_and_english_sentences` | 覆盖「A class whose instances are single test cases」：chinese and english sentences |
| 13 | `SplitTest` | `test_configured_limit_is_not_capped` | 覆盖「A class whose instances are single test cases」：configured limit is not capped |
| 14 | `SplitTest` | `test_message_limit` | 覆盖「A class whose instances are single test cases」：message limit |
| 15 | `SplitTest` | `test_numeric_separators_are_not_boundaries` | 覆盖「A class whose instances are single test cases」：numeric separators are not boundaries |
| 16 | `SplitTest` | `test_packing_respects_limit` | 覆盖「A class whose instances are single test cases」：packing respects limit |
| 17 | `SplitTest` | `test_quoted_end_is_a_boundary` | 覆盖「A class whose instances are single test cases」：quoted end is a boundary |
| 18 | `SplitTest` | `test_single_piece_over_limit` | 覆盖「A class whose instances are single test cases」：single piece over limit |
| 19 | `ValidationTest` | `test_bracket_quotes_pair_and_do_not_split` | 「」成对可用，且引号内的标点不切段。 |
| 20 | `ValidationTest` | `test_invisible_character_named_in_error` | 不可见字符以名字出现，不塞一个看不见的字符进报错。 |
| 21 | `ValidationTest` | `test_non_speakable_symbols_are_accepted` | 不发音的符号不在输入侧拦，交给合成前清洗。 |
| 22 | `ValidationTest` | `test_path_and_book_title_chars_allowed` | 文件名符号与书名号可以念，且不破坏切段。 |
| 23 | `ValidationTest` | `test_rejects_control_characters` | 控制字符会改变切段后各段拼接的含义，必须在输入侧拦住。 |
| 24 | `ValidationTest` | `test_rejects_empty_and_missing_end` | 覆盖「A class whose instances are single test cases」：rejects empty and missing end |
| 25 | `ValidationTest` | `test_rejects_empty_pairs` | 覆盖「A class whose instances are single test cases」：rejects empty pairs |
| 26 | `ValidationTest` | `test_rejects_leading_boundary` | 覆盖「A class whose instances are single test cases」：rejects leading boundary |
| 27 | `ValidationTest` | `test_rejects_math_context` | 覆盖「A class whose instances are single test cases」：rejects math context |
| 28 | `ValidationTest` | `test_rejects_percent_without_number` | 覆盖「A class whose instances are single test cases」：rejects percent without number |
| 29 | `ValidationTest` | `test_rejects_unmatched_book_title` | 书名号同样要求配对。 |
| 30 | `ValidationTest` | `test_rejects_unmatched_pairs` | 覆盖「A class whose instances are single test cases」：rejects unmatched pairs |
| 31 | `ValidationTest` | `test_reports_rule_in_error` | 报错要说明规则是什么，别只说这个字符不行。 |

## test_anthropic_provider.py

共 30 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `EndpointAndErrorTest` | `test_http_error_response_is_mapped` | 覆盖「A class whose instances are single test cases」：http error response is mapped |
| 2 | `EndpointAndErrorTest` | `test_http_errors_use_the_anthropic_table_and_keep_upstream_detail` | 覆盖「A class whose instances are single test cases」：http errors use the anthropic table and keep upstream detail |
| 3 | `EndpointAndErrorTest` | `test_messages_url_variants` | 覆盖「A class whose instances are single test cases」：messages url variants |
| 4 | `EndpointAndErrorTest` | `test_missing_credentials_fail_before_any_network_call` | 覆盖「A class whose instances are single test cases」：missing credentials fail before any network call |
| 5 | `EndpointAndErrorTest` | `test_stream_posts_headers_and_payload_then_parses_sse` | 覆盖「A class whose instances are single test cases」：stream posts headers and payload then parses sse |
| 6 | `EndpointAndErrorTest` | `test_stream_watchdog_stops_a_stalled_upstream` | 覆盖「A class whose instances are single test cases」：stream watchdog stops a stalled upstream |
| 7 | `MessageConversionTest` | `test_assistant_tool_calls_become_tool_use_blocks` | 覆盖「A class whose instances are single test cases」：assistant tool calls become tool use blocks |
| 8 | `MessageConversionTest` | `test_consecutive_tool_results_merge_into_one_user_message` | 覆盖「A class whose instances are single test cases」：consecutive tool results merge into one user message |
| 9 | `MessageConversionTest` | `test_dangling_tool_result_is_dropped` | 覆盖「A class whose instances are single test cases」：dangling tool result is dropped |
| 10 | `MessageConversionTest` | `test_disabled_thinking_does_not_replay_stored_blocks` | 思考关闭时不带 thinking 块：官方端点会拒“思考未开启却带块”。 |
| 11 | `MessageConversionTest` | `test_duplicate_tool_ids_are_suffixed_and_results_follow` | 覆盖「A class whose instances are single test cases」：duplicate tool ids are suffixed and results follow |
| 12 | `MessageConversionTest` | `test_image_urls_are_split_into_image_blocks` | 覆盖「A class whose instances are single test cases」：image urls are split into image blocks |
| 13 | `MessageConversionTest` | `test_leading_assistant_is_dropped` | 覆盖「A class whose instances are single test cases」：leading assistant is dropped |
| 14 | `MessageConversionTest` | `test_logic_shaped_tool_becomes_a_valid_object_schema` | `ToolRegistry.schemas()` 给的是属性映射，必须包装成 object schema。 |
| 15 | `MessageConversionTest` | `test_system_is_hoisted_and_user_text_becomes_a_block` | 覆盖「A class whose instances are single test cases」：system is hoisted and user text becomes a block |
| 16 | `MessageConversionTest` | `test_thinking_block_with_empty_text_is_still_replayed` | 正文为空、签名在的思考块也要回传。 |
| 17 | `MessageConversionTest` | `test_thinking_blocks_replay_across_turns` | 覆盖「A class whose instances are single test cases」：thinking blocks replay across turns |
| 18 | `MessageConversionTest` | `test_thinking_is_enabled_only_when_the_budget_fits` | 覆盖「A class whose instances are single test cases」：thinking is enabled only when the budget fits |
| 19 | `MessageConversionTest` | `test_thinking_off_is_sent_as_disabled_not_omitted` | 覆盖「A class whose instances are single test cases」：thinking off is sent as disabled not omitted |
| 20 | `MessageConversionTest` | `test_tool_turn_without_thinking_blocks_disables_thinking` | 历史工具往返丢了 thinking 块就补不回来，本回合只能关掉思考，否则必被拒。 |
| 21 | `MessageConversionTest` | `test_tools_payload_accepts_both_declaration_shapes` | 覆盖「A class whose instances are single test cases」：tools payload accepts both declaration shapes |
| 22 | `StreamAssemblyTest` | `test_cache_fields_default_to_zero_when_absent` | 覆盖「A class whose instances are single test cases」：cache fields default to zero when absent |
| 23 | `StreamAssemblyTest` | `test_error_event_becomes_model_request_error` | 覆盖「A class whose instances are single test cases」：error event becomes model request error |
| 24 | `StreamAssemblyTest` | `test_invalid_tool_json_degrades_to_empty_arguments` | 覆盖「A class whose instances are single test cases」：invalid tool json degrades to empty arguments |
| 25 | `StreamAssemblyTest` | `test_meta_is_emitted_for_thinking_even_without_tool_calls` | 覆盖「A class whose instances are single test cases」：meta is emitted for thinking even without tool calls |
| 26 | `StreamAssemblyTest` | `test_missing_tool_id_gets_a_generated_one` | 覆盖「A class whose instances are single test cases」：missing tool id gets a generated one |
| 27 | `StreamAssemblyTest` | `test_ping_and_unknown_events_are_ignored` | 覆盖「A class whose instances are single test cases」：ping and unknown events are ignored |
| 28 | `StreamAssemblyTest` | `test_text_deltas_stream_through_and_usage_is_mapped` | 覆盖「A class whose instances are single test cases」：text deltas stream through and usage is mapped |
| 29 | `StreamAssemblyTest` | `test_thinking_and_tool_use_are_reassembled` | 覆盖「A class whose instances are single test cases」：thinking and tool use are reassembled |
| 30 | `StreamAssemblyTest` | `test_thinking_without_signature_is_skipped_with_a_warning` | 覆盖「A class whose instances are single test cases」：thinking without signature is skipped with a warning |

## test_app_context.py

共 11 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `AppContextTest` | `test_dispose_all_clears_everything` | dispose_all 后全部服务被清理；旧句柄仍幂等。 |
| 2 | `AppContextTest` | `test_dispose_all_empty_ok` | 无注册时 dispose_all 为无操作。 |
| 3 | `AppContextTest` | `test_dispose_all_runs_in_reverse_registration_order` | dispose_all 按注册逆序调用 disposer（后注册先清理）。 |
| 4 | `AppContextTest` | `test_dispose_then_dispose_all_consistent` | 先单独注销一个，再 dispose_all：剩余全部清理、无残留。 |
| 5 | `AppContextTest` | `test_disposer_idempotent` | disposer 幂等：二次调用无副作用，且不阻挡同名再注册。 |
| 6 | `AppContextTest` | `test_disposer_removes_service` | disposer 调用后服务被注销。 |
| 7 | `AppContextTest` | `test_get_missing_raises` | 未注册服务解析抛 KeyError。 |
| 8 | `AppContextTest` | `test_none_value_service_fully_disposed` | None 值服务：dispose 后内部登记无残留；dispose_all 不遗漏。 |
| 9 | `AppContextTest` | `test_register_and_get` | 注册后可解析回同一对象。 |
| 10 | `AppContextTest` | `test_register_duplicate_rejected` | 重复注册被拒（防装配错误）。 |
| 11 | `AppContextTest` | `test_register_empty_name_rejected` | 空名称注册被拒。 |

## test_app_context_wiring.py

共 15 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `AppAttributeDelegationTest` | `test_app_holds_no_duplicate_service_state` | 覆盖「App 属性即上下文快捷方式（无双份状态）」：app holds no duplicate service state |
| 2 | `AppAttributeDelegationTest` | `test_every_attribute_resolves_to_context_service` | 覆盖「App 属性即上下文快捷方式（无双份状态）」：every attribute resolves to context service |
| 3 | `AppAttributeDelegationTest` | `test_gate_still_resolves_through_session_registry` | 覆盖「App 属性即上下文快捷方式（无双份状态）」：gate still resolves through session registry |
| 4 | `AppAttributeDelegationTest` | `test_service_attributes_are_read_only` | 覆盖「App 属性即上下文快捷方式（无双份状态）」：service attributes are read only |
| 5 | `DisposeTest` | `test_dispose_clears_services_and_sessions` | 覆盖「进程停机释放」：dispose clears services and sessions |
| 6 | `DisposeTest` | `test_dispose_is_idempotent` | 覆盖「进程停机释放」：dispose is idempotent |
| 7 | `DisposeTest` | `test_dispose_releases_default_bucket_gate` | 顺序保证：默认桶门控是惰性造的，若先清容器则永远漏释放。 |
| 8 | `DisposeTest` | `test_runner_registered_and_mesh_activator_wired` | 覆盖「进程停机释放」：runner registered and mesh activator wired |
| 9 | `ProcessServiceRegistryTest` | `test_all_required_services_registered` | 覆盖「进程级服务登记」：all required services registered |
| 10 | `ProcessServiceRegistryTest` | `test_build_app_is_context_backed` | 覆盖「进程级服务登记」：build app is context backed |
| 11 | `ProcessServiceRegistryTest` | `test_compactor_factory_registered_by_default` | 压缩器在装配期就位。 |
| 12 | `ProcessServiceRegistryTest` | `test_context_and_compactor_factories_default_on` | 上下文管线与压缩器默认装配。 |
| 13 | `ProcessServiceRegistryTest` | `test_duplicate_registration_still_rejected` | 覆盖「进程级服务登记」：duplicate registration still rejected |
| 14 | `ProcessServiceRegistryTest` | `test_optional_services_registered_when_injected` | 覆盖「进程级服务登记」：optional services registered when injected |
| 15 | `ProcessServiceRegistryTest` | `test_store_absent_when_not_injected` | store 未注入时不登记（会话持久化是可选面）。 |

## test_architecture_hygiene.py

共 21 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `GateSinglePathAstTest` | `test_content_tools_assign_attr` | 覆盖「负例：Attribute / Call / Assign / 导入别名伪装须被 AST 抓住」：content tools assign attr |
| 2 | `GateSinglePathAstTest` | `test_fallback_gate_attribute` | 覆盖「负例：Attribute / Call / Assign / 导入别名伪装须被 AST 抓住」：fallback gate attribute |
| 3 | `GateSinglePathAstTest` | `test_gate_resolver_call_attr` | 覆盖「负例：Attribute / Call / Assign / 导入别名伪装须被 AST 抓住」：gate resolver call attr |
| 4 | `GateSinglePathAstTest` | `test_innocuous_code_passes` | 覆盖「负例：Attribute / Call / Assign / 导入别名伪装须被 AST 抓住」：innocuous code passes |
| 5 | `GateSinglePathAstTest` | `test_preview_tools_keyword` | 覆盖「负例：Attribute / Call / Assign / 导入别名伪装须被 AST 抓住」：preview tools keyword |
| 6 | `GateSinglePathAstTest` | `test_preview_tools_tuple_unpack` | 覆盖「负例：Attribute / Call / Assign / 导入别名伪装须被 AST 抓住」：preview tools tuple unpack |
| 7 | `GateSinglePathAstTest` | `test_register_write_path_keys_call` | 覆盖「负例：Attribute / Call / Assign / 导入别名伪装须被 AST 抓住」：register write path keys call |
| 8 | `GateSinglePathAstTest` | `test_tool_path_keys_name` | 覆盖「负例：Attribute / Call / Assign / 导入别名伪装须被 AST 抓住」：tool path keys name |
| 9 | `GateSinglePathAstTest` | `test_unregister_write_path_keys_import_alias` | 覆盖「负例：Attribute / Call / Assign / 导入别名伪装须被 AST 抓住」：unregister write path keys import alias |
| 10 | `ModuleBoundaryAstTest` | `test_compactor_contract_import_passes` | 覆盖「A class whose instances are single test cases」：compactor contract import passes |
| 11 | `ModuleBoundaryAstTest` | `test_compactor_pipeline_import_caught` | 覆盖「A class whose instances are single test cases」：compactor pipeline import caught |
| 12 | `ModuleBoundaryAstTest` | `test_provider_concrete_sibling_caught` | 覆盖「A class whose instances are single test cases」：provider concrete sibling caught |
| 13 | `ModuleBoundaryAstTest` | `test_provider_neutral_imports_pass` | 覆盖「A class whose instances are single test cases」：provider neutral imports pass |
| 14 | `QualityGateShimAstTest` | `test_comment_mention_passes` | 覆盖「A class whose instances are single test cases」：comment mention passes |
| 15 | `QualityGateShimAstTest` | `test_import_quality_gate_caught` | 覆盖「A class whose instances are single test cases」：import quality gate caught |
| 16 | `SameLayerPrivateImportTest` | `test_private_same_layer_caught` | 覆盖「A class whose instances are single test cases」：private same layer caught |
| 17 | `SameLayerPrivateImportTest` | `test_public_same_layer_passes` | 覆盖「A class whose instances are single test cases」：public same layer passes |
| 18 | `SilentSystemPromptCheckTest` | `test_external_package_root_does_not_crash` | 覆盖「A class whose instances are single test cases」：external package root does not crash |
| 19 | `SilentSystemPromptCheckTest` | `test_nonstandard_indent_and_as_clause_caught` | 覆盖「A class whose instances are single test cases」：nonstandard indent and as clause caught |
| 20 | `TestMethodNameGateTest` | `test_bad_test_prefix_caught` | 覆盖「A class whose instances are single test cases」：bad test prefix caught |
| 21 | `TestMethodNameGateTest` | `test_public_test_prefix_passes` | 覆盖「A class whose instances are single test cases」：public test prefix passes |

## test_artifact_lock.py

共 16 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ArtifactLockTest` | `test_acquire_records_holder` | 覆盖「锁的互斥、回收与释放语义」：acquire records holder |
| 2 | `ArtifactLockTest` | `test_force_breaks_live_holder` | 覆盖「锁的互斥、回收与释放语义」：force breaks live holder |
| 3 | `ArtifactLockTest` | `test_half_written_lock_holds_until_grace_period` | 覆盖「锁的互斥、回收与释放语义」：half written lock holds until grace period |
| 4 | `ArtifactLockTest` | `test_half_written_lock_is_reclaimed_after_grace_period` | 覆盖「锁的互斥、回收与释放语义」：half written lock is reclaimed after grace period |
| 5 | `ArtifactLockTest` | `test_holder_with_dead_pid_is_reclaimed` | 覆盖「锁的互斥、回收与释放语义」：holder with dead pid is reclaimed |
| 6 | `ArtifactLockTest` | `test_parse_holder_rejects_garbage` | 覆盖「锁的互斥、回收与释放语义」：parse holder rejects garbage |
| 7 | `ArtifactLockTest` | `test_release_frees_lock_for_next_owner` | 覆盖「锁的互斥、回收与释放语义」：release frees lock for next owner |
| 8 | `ArtifactLockTest` | `test_release_is_idempotent` | 覆盖「锁的互斥、回收与释放语义」：release is idempotent |
| 9 | `ArtifactLockTest` | `test_release_keeps_foreign_lock` | 覆盖「锁的互斥、回收与释放语义」：release keeps foreign lock |
| 10 | `ArtifactLockTest` | `test_second_owner_is_rejected_with_holder_info` | 覆盖「锁的互斥、回收与释放语义」：second owner is rejected with holder info |
| 11 | `ArtifactLockTest` | `test_wait_succeeds_after_holder_releases` | 覆盖「锁的互斥、回收与释放语义」：wait succeeds after holder releases |
| 12 | `CoverageBusyTest` | `test_check_locked_skips_when_data_changes_during_measure` | 覆盖「有写者持锁时，覆盖率校验必须跳过而不是拿半份数据判失败」：check locked skips when data changes during measure |
| 13 | `CoverageBusyTest` | `test_main_skips_when_writer_holds_lock` | 覆盖「有写者持锁时，覆盖率校验必须跳过而不是拿半份数据判失败」：main skips when writer holds lock |
| 14 | `CoverageBusyTest` | `test_stamp_is_none_for_missing_file` | 覆盖「有写者持锁时，覆盖率校验必须跳过而不是拿半份数据判失败」：stamp is none for missing file |
| 15 | `CoveragePublishTest` | `test_build_command_writes_unique_data_file` | 覆盖「覆盖率数据先落独立文件再发布，读侧不会读到半份数据」：build command writes unique data file |
| 16 | `CoveragePublishTest` | `test_publish_replaces_target` | 覆盖「覆盖率数据先落独立文件再发布，读侧不会读到半份数据」：publish replaces target |

## test_attachments_autonomy.py

共 21 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `AutonomyTest` | `test_live_state_roundtrip` | 覆盖「自主模式的存储与续跑判定」：live state roundtrip |
| 2 | `AutonomyTest` | `test_no_auto_continue_means_no_continue` | 覆盖「自主模式的存储与续跑判定」：no auto continue means no continue |
| 3 | `AutonomyTest` | `test_per_conversation` | 覆盖「自主模式的存储与续跑判定」：per conversation |
| 4 | `AutonomyTest` | `test_runner_auto_continue_check_used` | `SessionRunner(auto_continue=...)` 被真正查询；判断函数抛错必须原样抛出，不得吞掉。 |
| 5 | `NormalizeImagesTest` | `test_accepts_valid_image` | 覆盖「服务端 images 校验」：accepts valid image |
| 6 | `NormalizeImagesTest` | `test_caps_at_max_images` | 覆盖「服务端 images 校验」：caps at max images |
| 7 | `NormalizeImagesTest` | `test_drops_empty_or_missing_data` | 覆盖「服务端 images 校验」：drops empty or missing data |
| 8 | `NormalizeImagesTest` | `test_drops_non_dict_and_non_list` | 覆盖「服务端 images 校验」：drops non dict and non list |
| 9 | `NormalizeImagesTest` | `test_drops_non_image_mime` | 覆盖「服务端 images 校验」：drops non image mime |
| 10 | `NormalizeImagesTest` | `test_keeps_valid_when_mixed_with_invalid` | 非法项静默丢弃，不连累合法项（附件是增强项）。 |
| 11 | `NormalizeImagesTest` | `test_mime_is_lowercased` | 覆盖「服务端 images 校验」：mime is lowercased |
| 12 | `UserContentTest` | `test_derive_messages_builds_multimodal_user_message` | 覆盖「附件 → 多模态 content」：derive messages builds multimodal user message |
| 13 | `UserContentTest` | `test_derive_messages_without_attachments_stays_string` | 覆盖「附件 → 多模态 content」：derive messages without attachments stays string |
| 14 | `UserContentTest` | `test_image_only_has_no_empty_text_part` | 纯截图提问：不得插入空文本段。 |
| 15 | `UserContentTest` | `test_input_module_emits_attachment_reference` | 覆盖「附件 → 多模态 content」：input module emits attachment reference |
| 16 | `UserContentTest` | `test_invalid_attachment_ignored` | 覆盖「附件 → 多模态 content」：invalid attachment ignored |
| 17 | `UserContentTest` | `test_no_attachments_is_plain_string` | 覆盖「附件 → 多模态 content」：no attachments is plain string |
| 18 | `UserContentTest` | `test_text_and_image_parts` | 覆盖「附件 → 多模态 content」：text and image parts |
| 19 | `UserContentTest` | `test_user_content_keeps_attachment_reference` | 覆盖「附件 → 多模态 content」：user content keeps attachment reference |
| 20 | `VisionDegradeTest` | `test_any_model_keeps_image_parts` | 图片一律原样下发 —— 不按模型名猜能力、不做降级剥图。 |
| 21 | `VisionDegradeTest` | `test_image_only_message_is_not_empty` | 覆盖「图片一律原样下发：没有任何按模型名降级剥图的分支」：image only message is not empty |

## test_auth_security.py

共 7 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `AuthSecurityTest` | `test_atomic_failure_leaves_no_target` | 覆盖「A class whose instances are single test cases」：atomic failure leaves no target |
| 2 | `AuthSecurityTest` | `test_audit_hot_path_does_not_spawn` | 覆盖「A class whose instances are single test cases」：audit hot path does not spawn |
| 3 | `AuthSecurityTest` | `test_directory_and_atomic_secret` | 覆盖「A class whose instances are single test cases」：directory and atomic secret |
| 4 | `AuthSecurityTest` | `test_missing_path_is_rejected` | 覆盖「A class whose instances are single test cases」：missing path is rejected |
| 5 | `AuthSecurityTest` | `test_widened_acl_is_rejected_immediately` | 覆盖「A class whose instances are single test cases」：widened acl is rejected immediately |
| 6 | `AuthSecurityTest` | `test_widened_directory_is_repaired` | 覆盖「A class whose instances are single test cases」：widened directory is repaired |
| 7 | `AuthSecurityTest` | `test_windows_timeout_is_security_error` | 覆盖「A class whose instances are single test cases」：windows timeout is security error |

## test_backend_slot_table.py

共 2 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `BackendSlotTableTest` | `test_fragment_paths_do_not_use_retired_backend_prefix` | 覆盖「A class whose instances are single test cases」：fragment paths do not use retired backend prefix |
| 2 | `BackendSlotTableTest` | `test_retired_seed_and_tree_files_are_absent` | 覆盖「A class whose instances are single test cases」：retired seed and tree files are absent |

## test_background_tasks.py

共 19 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `BackgroundNoticeDeliveryTest` | `test_notice_handler_marks_running_session_for_insertion` | 覆盖「A class whose instances are single test cases」：notice handler marks running session for insertion |
| 2 | `BackgroundTaskManagerTest` | `test_app_wires_manager_and_tool` | 覆盖「A class whose instances are single test cases」：app wires manager and tool |
| 3 | `BackgroundTaskManagerTest` | `test_argv_is_not_shell_interpreted` | 覆盖「A class whose instances are single test cases」：argv is not shell interpreted |
| 4 | `BackgroundTaskManagerTest` | `test_background_process_sees_user_paths` | 覆盖「A class whose instances are single test cases」：background process sees user paths |
| 5 | `BackgroundTaskManagerTest` | `test_batch_groups_tasks_and_filters_exact_id` | 覆盖「A class whose instances are single test cases」：batch groups tasks and filters exact id |
| 6 | `BackgroundTaskManagerTest` | `test_batch_returns_all_tasks_without_pagination` | 覆盖「A class whose instances are single test cases」：batch returns all tasks without pagination |
| 7 | `BackgroundTaskManagerTest` | `test_cancel_all_stops_running_and_pending_only_for_target_session` | 覆盖「A class whose instances are single test cases」：cancel all stops running and pending only for target session |
| 8 | `BackgroundTaskManagerTest` | `test_cancel_queued_task` | 覆盖「A class whose instances are single test cases」：cancel queued task |
| 9 | `BackgroundTaskManagerTest` | `test_completed_output_and_history` | 覆盖「A class whose instances are single test cases」：completed output and history |
| 10 | `BackgroundTaskManagerTest` | `test_cwd_outside_root_rejected` | 覆盖「A class whose instances are single test cases」：cwd outside root rejected |
| 11 | `BackgroundTaskManagerTest` | `test_env_allowlist_keeps_user_paths_excludes_secrets` | 覆盖「A class whose instances are single test cases」：env allowlist keeps user paths excludes secrets |
| 12 | `BackgroundTaskManagerTest` | `test_execution_timeout_and_running_cancel` | 覆盖「A class whose instances are single test cases」：execution timeout and running cancel |
| 13 | `BackgroundTaskManagerTest` | `test_failed_termination_is_reported_and_single_cancel_can_retry` | 覆盖「A class whose instances are single test cases」：failed termination is reported and single cancel can retry |
| 14 | `BackgroundTaskManagerTest` | `test_label_required_but_not_unique` | 覆盖「A class whose instances are single test cases」：label required but not unique |
| 15 | `BackgroundTaskManagerTest` | `test_output_cursor_rebases_after_buffer_trim` | 覆盖「A class whose instances are single test cases」：output cursor rebases after buffer trim |
| 16 | `BackgroundTaskManagerTest` | `test_plan_mode_rejects_create` | 覆盖「A class whose instances are single test cases」：plan mode rejects create |
| 17 | `BackgroundTaskManagerTest` | `test_queue_capacity_and_cid_isolation` | 覆盖「A class whose instances are single test cases」：queue capacity and cid isolation |
| 18 | `BackgroundTaskManagerTest` | `test_system_notice_metadata_survives_queue_and_history` | 覆盖「A class whose instances are single test cases」：system notice metadata survives queue and history |
| 19 | `BackgroundTaskManagerTest` | `test_tool_dispatch_create_list_output_cancel` | 覆盖「A class whose instances are single test cases」：tool dispatch create list output cancel |

## test_base_settings_plugin.py

共 6 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `BaseSettingsFragmentTest` | `test_does_not_register_model_panel` | 模型设置面板归 multi_model，不归本插件。 |
| 2 | `BaseSettingsFragmentTest` | `test_each_item_belongs_to_its_panel` | 覆盖「面板恰 4 条、条目恰 12 条、每条归属正确」：each item belongs to its panel |
| 3 | `BaseSettingsFragmentTest` | `test_items_are_exactly_the_declared` | 覆盖「面板恰 4 条、条目恰 12 条、每条归属正确」：items are exactly the declared |
| 4 | `BaseSettingsFragmentTest` | `test_items_use_field_factories` | 条目由 `make_field_*` 造（带 save/load 闭包），面板由 `make_panel_*` 造。 |
| 5 | `BaseSettingsFragmentTest` | `test_panels_are_exactly_the_four` | 覆盖「面板恰 4 条、条目恰 12 条、每条归属正确」：panels are exactly the four |
| 6 | `BaseSettingsFragmentTest` | `test_retention_setting_has_a_one_round_floor` | 覆盖「面板恰 4 条、条目恰 12 条、每条归属正确」：retention setting has a one round floor |

## test_batch_f_tools.py

共 26 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `IpGeolocateTest` | `test_private_ip_normalized_to_export_lookup` | 覆盖「ip 定位」：private ip normalized to export lookup |
| 2 | `IpGeolocateTest` | `test_public_ip_path_with_loopback_variants` | 覆盖「ip 定位」：public ip path with loopback variants |
| 3 | `IpGeolocateTest` | `test_success_false_structured_error` | 覆盖「ip 定位」：success false structured error |
| 4 | `ReviewConclusionTest` | `test_call_is_submit_not_format_check` | 调用即提交：没有"仅格式校验"档；返回里不含 dry_run。 |
| 5 | `ReviewConclusionTest` | `test_cancel_preview_and_invalid` | 覆盖「review 提交与解锁（经 ToolTurnContext.session.gate）」：cancel preview and invalid |
| 6 | `ReviewConclusionTest` | `test_confirm_unlock_and_review_done` | 覆盖「review 提交与解锁（经 ToolTurnContext.session.gate）」：confirm unlock and review done |
| 7 | `ReviewConclusionTest` | `test_short_conclusion_and_missing_file_name_rejected` | 覆盖「review 提交与解锁（经 ToolTurnContext.session.gate）」：short conclusion and missing file name rejected |
| 8 | `SkillsLibraryTest` | `test_file_without_metadata_is_not_a_skill` | 无元数据头的 `.md` 不进清单：那是技能携带的附属文档。 |
| 9 | `SkillsLibraryTest` | `test_metadata_head_after_blank_lines_is_recognised` | 元数据头前允许空行：判据是「第一个非空行」，不是「第一行」。 |
| 10 | `SkillsLibraryTest` | `test_metadata_read_error_falls_back_to_not_a_skill` | 读不出首部时按「不是技能」处理：宁可漏收，也不把读失败当技能收进来。 |
| 11 | `SkillsLibraryTest` | `test_scan_list_and_matching` | 覆盖「Skills 库」：scan list and matching |
| 12 | `SkillsLibraryTest` | `test_truncation_and_incremental_rescan` | 覆盖「Skills 库」：truncation and incremental rescan |
| 13 | `SkillsListNeverDoublesTest` | `test_auto_load_count_ignores_duplicate_entries` | 覆盖「清单翻倍防线：库内出现重复条目时，清单仍只列一份」：auto load count ignores duplicate entries |
| 14 | `SkillsListNeverDoublesTest` | `test_concurrent_rescan_replaces_the_list` | 并发重扫必须整表换上，不能在旧表上追加。 |
| 15 | `SkillsListNeverDoublesTest` | `test_different_path_spelling_counts_once` | 同一文件的两种路径写法不能让 `len(list_skills())` 变成两倍。 |
| 16 | `SkillsListNeverDoublesTest` | `test_duplicate_entries_do_not_double_the_catalog` | 覆盖「清单翻倍防线：库内出现重复条目时，清单仍只列一份」：duplicate entries do not double the catalog |
| 17 | `SkillsListNeverDoublesTest` | `test_rescan_does_not_append_twice` | 覆盖「清单翻倍防线：库内出现重复条目时，清单仍只列一份」：rescan does not append twice |
| 18 | `SkillsSourceTest` | `test_catalog_separates_builtin_and_external` | 覆盖「内置根与外置根：合并、覆盖、auto_load」：catalog separates builtin and external |
| 19 | `SkillsSourceTest` | `test_external_overrides_builtin_and_both_auto_loads` | 覆盖「内置根与外置根：合并、覆盖、auto_load」：external overrides builtin and both auto loads |
| 20 | `SkillsSourceTest` | `test_resource_directory_section_has_both_sources` | 覆盖「内置根与外置根：合并、覆盖、auto_load」：resource directory section has both sources |
| 21 | `SkillsSourceTest` | `test_tool_description_does_not_embed_external_dir` | 覆盖「内置根与外置根：合并、覆盖、auto_load」：tool description does not embed external dir |
| 22 | `SkillsToolTest` | `test_list_read_and_lookup_error` | 覆盖「skills 工具」：list read and lookup error |
| 23 | `WeatherTest` | `test_cn_alias_direct_resolution` | 覆盖「天气查询」：cn alias direct resolution |
| 24 | `WeatherTest` | `test_coordinates_and_days_clamp` | 覆盖「天气查询」：coordinates and days clamp |
| 25 | `WeatherTest` | `test_location_not_found` | 覆盖「天气查询」：location not found |
| 26 | `WeatherTest` | `test_scoring_prefers_exact_and_major` | 覆盖「天气查询」：scoring prefers exact and major |

## test_catalog.py

共 8 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `CatalogDisplayTest` | `test_every_tool_has_display` | 覆盖「目录带 `display`（中文名 + 图标），来源是工具自己的声明」：every tool has display |
| 2 | `CatalogDisplayTest` | `test_render_includes_display` | 覆盖「目录带 `display`（中文名 + 图标），来源是工具自己的声明」：render includes display |
| 3 | `CheckCatalogTest` | `test_corrupt_file_detected` | 覆盖「校验器：缺失 / 损坏 / 漂移三式检出（仓库零漂移由 CI 的 check_catalog 守…」：corrupt file detected |
| 4 | `CheckCatalogTest` | `test_drift_detected` | 篡改三式（删 echo / 改 commit_write / 增 ghost）逐一被定位。 |
| 5 | `CheckCatalogTest` | `test_missing_file_detected` | 覆盖「校验器：缺失 / 损坏 / 漂移三式检出（仓库零漂移由 CI 的 check_catalog 守…」：missing file detected |
| 6 | `RenderCatalogTest` | `test_render_deterministic` | 同一装配集两次渲染逐字节一致；LF 换行、无 CRLF。 |
| 7 | `RenderCatalogTest` | `test_render_sorted_and_complete` | JSON 可解析；工具按名称排序；四个字段齐全。 |
| 8 | `RenderCatalogTest` | `test_write_catalog_roundtrip` | 写出文件与渲染文本逐字节一致（临时目录），无 CRLF。 |

## test_chat_layout_browser.py

共 2 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ChatLayoutBrowserTest` | `test_bottom_blank_space_scrolls_messages_without_covering_last_message` | 覆盖「A class whose instances are single test cases」：bottom blank space scrolls messages without covering last message |
| 2 | `ChatLayoutBrowserTest` | `test_dynamic_composer_height_preserves_reading_and_bottom_follow` | 覆盖「A class whose instances are single test cases」：dynamic composer height preserves reading and bottom follow |

## test_check_slots.py

共 25 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `CheckEntryTest` | `test_main_resolve_reports_plugin_skips` | 覆盖「A class whose instances are single test cases」：main resolve reports plugin skips |
| 2 | `CheckEntryTest` | `test_main_returns_zero_on_repo_config` | 覆盖「A class whose instances are single test cases」：main returns zero on repo config |
| 3 | `CheckEntryTest` | `test_missing_file_is_reported` | 覆盖「A class whose instances are single test cases」：missing file is reported |
| 4 | `CheckEntryTest` | `test_resolve_does_not_fail_on_plugin_factory` | --resolve 不把插件实现当失败（仅跳过）；静态片段含插件路径另计。 |
| 5 | `CheckEntryTest` | `test_resolve_switch_reports_unresolvable` | 覆盖「A class whose instances are single test cases」：resolve switch reports unresolvable |
| 6 | `CheckEntryTest` | `test_static_check_does_not_import` | 默认路径不得触发真实导入：factory 指向不存在的模块也应通过。 |
| 7 | `FactoryShapeTest` | `test_factory_shapes_skips_declarative_and_container` | 覆盖「A class whose instances are single test cases」：factory shapes skips declarative and container |
| 8 | `FactoryShapeTest` | `test_factory_shapes_uses_node_path` | factory_shapes 自带路径判据；绕过 parse 直接构造才能单独测这一层。 |
| 9 | `FactoryShapeTest` | `test_host_form_is_accepted_on_any_path` | 覆盖「A class whose instances are single test cases」：host form is accepted on any path |
| 10 | `FactoryShapeTest` | `test_is_host_factory_and_is_plugin_path` | 覆盖「A class whose instances are single test cases」：is host factory and is plugin path |
| 11 | `FactoryShapeTest` | `test_missing_factory_is_left_to_loader_validation` | 缺 factory 由 SlotConfig.parse 拦下，门禁不再重复判。 |
| 12 | `FactoryShapeTest` | `test_plugin_form_is_accepted_under_plugin_path` | 覆盖「A class whose instances are single test cases」：plugin form is accepted under plugin path |
| 13 | `FactoryShapeTest` | `test_plugin_form_is_rejected_outside_plugin_path` | 覆盖「A class whose instances are single test cases」：plugin form is rejected outside plugin path |
| 14 | `FactoryShapeTest` | `test_rejects_malformed_forms` | 覆盖「A class whose instances are single test cases」：rejects malformed forms |
| 15 | `FactoryShapeTest` | `test_rejects_plugins_prefix` | 覆盖「A class whose instances are single test cases」：rejects plugins prefix |
| 16 | `FactoryShapeTest` | `test_rejects_slash_and_py` | 覆盖「A class whose instances are single test cases」：rejects slash and py |
| 17 | `FactoryShapeTest` | `test_static_fragment_must_not_hold_plugin_paths` | 静态片段出现 app/plugins/ 路径即报错（§2.14 与 §9 铁律项）。 |
| 18 | `FactoryShapeTest` | `test_static_fragment_without_plugin_paths_is_clean` | 覆盖「A class whose instances are single test cases」：static fragment without plugin paths is clean |
| 19 | `MergedCheckTest` | `test_clean_merged_repo_passes` | 覆盖「合并路径校验：插件片段里的空壳、坏 factory、坏 requires 必须被门禁抓到」：clean merged repo passes |
| 20 | `MergedCheckTest` | `test_merged_problems_reports_origin_fragment` | 报错要能看出问题来自哪个片段。 |
| 21 | `MergedCheckTest` | `test_missing_static_fragment_is_reported` | 覆盖「合并路径校验：插件片段里的空壳、坏 factory、坏 requires 必须被门禁抓到」：missing static fragment is reported |
| 22 | `MergedCheckTest` | `test_plugin_shell_node_is_reported` | 插件片段里的空壳节点：check() 必须返回非空且含该路径。 |
| 23 | `ResolvableTest` | `test_missing_and_non_callable_are_reported` | 覆盖「A class whose instances are single test cases」：missing and non callable are reported |
| 24 | `ResolvableTest` | `test_plugin_factory_is_skipped_not_failed` | 覆盖「A class whose instances are single test cases」：plugin factory is skipped not failed |
| 25 | `ResolvableTest` | `test_same_factory_is_resolved_once` | 覆盖「A class whose instances are single test cases」：same factory is resolved once |

## test_classic_adapter.py

共 112 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `HistoryAttachmentReplayTest` | `test_attachment_id_is_recomputable` | id 必须从事实派生：刷新前后一致，否则浏览器不会重试那张失败的图。 |
| 2 | `HistoryAttachmentReplayTest` | `test_history_items_carry_attachments_and_had_images` | 覆盖「带附件的会话刷新后必须能再看图」：history items carry attachments and had images |
| 3 | `HistoryAttachmentReplayTest` | `test_history_items_carry_compaction_record` | 覆盖「带附件的会话刷新后必须能再看图」：history items carry compaction record |
| 4 | `HistoryAttachmentReplayTest` | `test_history_prefers_reasoning_time` | 思考卡只显示推理时长，不再用整次模型调用时长。 |
| 5 | `HistoryAttachmentReplayTest` | `test_history_replays_each_reasoning_before_its_tools` | 思考定稿在 `model_message.reasoning_content`，刷新后按轮插回工具卡前面。 |
| 6 | `HistoryAttachmentReplayTest` | `test_history_tool_canceled_stays_distinct_from_failed` | 停止是独立终态，刷新后标题才能和失败分开上色。 |
| 7 | `HistoryAttachmentReplayTest` | `test_history_tool_done_keeps_images` | 刷新后看图条目仍带着像素，展开面板才能把图画出来。 |
| 8 | `HistoryAttachmentReplayTest` | `test_history_tool_item_carries_elapsed_seconds` | 覆盖「带附件的会话刷新后必须能再看图」：history tool item carries elapsed seconds |
| 9 | `HistoryAttachmentReplayTest` | `test_inline_multimodal_content_is_also_accepted` | 兜底形态：content 直接是多模态数组时也要解出附件。 |
| 10 | `HistoryAttachmentReplayTest` | `test_plain_text_message_is_unaffected` | 覆盖「带附件的会话刷新后必须能再看图」：plain text message is unaffected |
| 11 | `InboundContractTest` | `test_attachment_ignores_invalid_images` | `images` 里没有可用 base64 时不登记（经典界面只在数组非空时才重建附件条）。 |
| 12 | `InboundContractTest` | `test_attachment_missing_is_404` | 覆盖「老入参 → 内核 → 老返回体」：attachment missing is 404 |
| 13 | `InboundContractTest` | `test_attachment_returns_image_bytes_not_json` | 经典界面用 `<img src>` 直接引用（il.js:7），所以必须返回字节而不是 JSON。 |
| 14 | `InboundContractTest` | `test_confirmation_reads_restore_cold_state_without_creating_session` | 覆盖「老入参 → 内核 → 老返回体」：confirmation reads restore cold state without creating session |
| 15 | `InboundContractTest` | `test_health_model_is_in_allowed_list` | `model` 必须在 `allowed_models` 里，否则经典界面白名单校验丢弃它 → 顶栏永远加载中。 |
| 16 | `InboundContractTest` | `test_history_cancels_suspended_tool_after_new_input` | 覆盖「老入参 → 内核 → 老返回体」：history cancels suspended tool after new input |
| 17 | `InboundContractTest` | `test_history_carries_context_layout_at_top_level` | `context_layout` 在顶层，`applyContextLayoutFromHistory` 读那里。 |
| 18 | `InboundContractTest` | `test_history_page_before_and_meta` | 覆盖「老入参 → 内核 → 老返回体」：history page before and meta |
| 19 | `InboundContractTest` | `test_history_rejects_bad_id` | 覆盖「老入参 → 内核 → 老返回体」：history rejects bad id |
| 20 | `InboundContractTest` | `test_history_returns_items_for_bubbles` | `items` 是刷新页面渲染气泡与工具卡的唯一来源（`renderHistoryItems`）。 |
| 21 | `InboundContractTest` | `test_history_returns_ok_true` | 回显必须带 `ok:true`，否则经典界面直接 return、整段历史不渲染。 |
| 22 | `InboundContractTest` | `test_history_todo_empty_when_none_active` | 没有清单（或已 `close`）时返回空数组，界面据此 `hideTodoList`。 |
| 23 | `InboundContractTest` | `test_history_todo_ignores_other_tools_items` | 检索结果的 `items`（`file` / `match`）不能进清单。 |
| 24 | `InboundContractTest` | `test_invalid_conversation_id_rejected_on_write` | 覆盖「老入参 → 内核 → 老返回体」：invalid conversation id rejected on write |
| 25 | `InboundContractTest` | `test_remember_attachments_merges_previous_pages` | 覆盖「老入参 → 内核 → 老返回体」：remember attachments merges previous pages |
| 26 | `InboundContractTest` | `test_sessions_read_id_not_conversation_id` | 经典界面读 `s.id`（`classic/js/chat/conversation.js` 的 `loadSessionRailList`）；`conversation_id` 不是它要的名字。 |
| 27 | `InboundContractTest` | `test_title_never_raises` | 覆盖「老入参 → 内核 → 老返回体」：title never raises |
| 28 | `InboundContractTest` | `test_ui_state_get_returns_only_client_independent_state` | GET 只回与客户端无关的那部分：哪些会话在跑。 |
| 29 | `InboundContractTest` | `test_ui_state_put_stores_nothing` | PUT 收到布局也不落盘；客户端不会因此报错。 |
| 30 | `InboundContractTest` | `test_ui_state_put_writes_no_layout_file` | 确认没有留下布局文件（服务端不该有客户端状态的副本）。 |
| 31 | `InboundContractTest` | `test_usage_accumulates_across_events` | 覆盖「老入参 → 内核 → 老返回体」：usage accumulates across events |
| 32 | `InboundContractTest` | `test_usage_accumulator_uses_different_field_names` | 累计端点用 `total_*`，与 SSE 的 `prompt_tokens` 不是一套（`classic/js/chat/context-usage.js` 的 `loadUsageAccumulator`）。 |
| 33 | `InboundContractTest` | `test_usage_hydrates_from_facts_after_state_reset` | 覆盖「老入参 → 内核 → 老返回体」：usage hydrates from facts after state reset |
| 34 | `InboundContractTest` | `test_warm_confirmation_snapshot_observes_other_store_and_rejects_old_card` | 覆盖「老入参 → 内核 → 老返回体」：warm confirmation snapshot observes other store and rejects old card |
| 35 | `OutboundContractTest` | `test_approval_suspension_is_not_a_choice_card` | 审批挂起发 `approval_required`，不发选项卡。 |
| 36 | `OutboundContractTest` | `test_assistant_delta_uses_delta_field` | 覆盖「内核事件 → 老事件。每条断言都对应经典界面真正读的字段」：assistant delta uses delta field |
| 37 | `OutboundContractTest` | `test_assistant_only_on_final_message_with_content` | 工具调用轮没有正文，发空 `assistant` 会让经典界面渲染一个空气泡。 |
| 38 | `OutboundContractTest` | `test_cancel_on_confirm_modal_records_a_declined_result` | 模态点「取消」（空 `confirm`）当作拒绝作答、记成工具结果， 与在端点里就地 `return 200 {"confirmed": False}` 行为不同。 |
| 39 | `OutboundContractTest` | `test_cancel_without_pending_does_not_start_an_empty_turn` | 过期回执以 409 返回。 |
| 40 | `OutboundContractTest` | `test_chat_bubble_layout_puts_image_above_text` | 图文气泡：图片在上、文字在下。 |
| 41 | `OutboundContractTest` | `test_confirm_card_comes_from_the_kernel_fact` | 待确认卡由内核专用事实 `turn_awaiting_user` 驱动。 |
| 42 | `OutboundContractTest` | `test_context_compacted_emits_card_payload` | 覆盖「内核事件 → 老事件。每条断言都对应经典界面真正读的字段」：context compacted emits card payload |
| 43 | `OutboundContractTest` | `test_context_layout_is_flat_with_segments` | `lastContextLayout = ev` 整包存下，所以 segments 在顶层（`classic/js/chat/stream.js` 的 `handleGlobalSseEvent`）。 |
| 44 | `OutboundContractTest` | `test_failed_run_type_switch_does_not_emit_mode_changed` | 失败时不能报"模式已切换"——那会让按钮显示一个并未生效的模式。 |
| 45 | `OutboundContractTest` | `test_incomplete_awaiting_fact_is_ignored` | 缺 `call_id` 或缺选项的事实不发卡（残缺数据不猜、不半渲染）。 |
| 46 | `OutboundContractTest` | `test_llm_request_model_is_never_empty` | 请求快照里的 `params.model` 不能是空串。 |
| 47 | `OutboundContractTest` | `test_malformed_arguments_do_not_break_the_stream` | `arguments` 不是对象时按空对象处理（经典界面只把它 JSON 化显示，不校验）。 |
| 48 | `OutboundContractTest` | `test_model_message_with_content_emits_response_done_and_assistant` | 覆盖「内核事件 → 老事件。每条断言都对应经典界面真正读的字段」：model message with content emits response done and assistant |
| 49 | `OutboundContractTest` | `test_only_a_real_suspension_asks_the_user` | 只有工具真挂起才发 `user_confirm_required`——经典界面收到它就弹模态。 |
| 50 | `OutboundContractTest` | `test_plain_failure_is_not_mistaken_for_confirm` | 普通失败不得被判成待确认——否则每个报错都会弹出确认框。 |
| 51 | `OutboundContractTest` | `test_reasoning_delta_requires_round` | `round` 必须与 `lastLlm.round` 相等，否则经典界面丢弃（`classic/js/chat/llm-rounds.js` 的 `appendReasoningDelta`）。 |
| 52 | `OutboundContractTest` | `test_reasoning_is_not_promoted_into_chat_area` | 思考内容不经对话区填充（它属于右侧步骤卡）。 |
| 53 | `OutboundContractTest` | `test_run_type_query_does_not_emit_mode_changed` | 查询模式不该发 `mode_changed`（会把按钮刷成同一个值，纯噪声）。 |
| 54 | `OutboundContractTest` | `test_run_type_switch_emits_mode_changed` | `run_type` 切模式后必须补 `mode_changed`，否则经典界面的模式按钮停在旧值。 |
| 55 | `OutboundContractTest` | `test_step_started_emits_llm_round_then_request` | `llm_round` 是 `reasoning_*` / `llm_request` 的前置（`classic/js/chat/llm-rounds.js` 的 `addLlmRound`）。 |
| 56 | `OutboundContractTest` | `test_todo_list_rides_on_tool_end` | 清单没有独立事件，挂在 `tool_end.todo_list_data` 上（`classic/js/chat/stream.js` 的 `handleGlobalSseEvent`）。 |
| 57 | `OutboundContractTest` | `test_tool_call_becomes_tool_start_with_call_id` | `tool_call_id` 是配对的唯一键；空则后续 `tool_end` 被整个忽略（`classic/js/chat/llm-rounds.js` 的 `onToolStart`）。 |
| 58 | `OutboundContractTest` | `test_tool_call_does_not_pre_empt_the_confirm_card` | `tool_call` 期不发待确认卡——卡片由内核事实驱动，避免重复发两张。 |
| 59 | `OutboundContractTest` | `test_tool_call_without_id_is_skipped` | 没有 id 就配不上 tool_end，宁可一条都不发（发了就是永远转圈的卡）。 |
| 60 | `OutboundContractTest` | `test_tool_done_images_ride_beside_preview` | 看图的像素走 `images`，不写进 `preview` 文本。 |
| 61 | `OutboundContractTest` | `test_tool_end_carries_elapsed_seconds` | 覆盖「内核事件 → 老事件。每条断言都对应经典界面真正读的字段」：tool end carries elapsed seconds |
| 62 | `OutboundContractTest` | `test_tool_result_preview_is_json_string` | `preview` 必须是 JSON 字符串（经典界面会 `JSON.parse`，`classic/js/tools/previews.js` 的 `fillToolPreview`）。 |
| 63 | `OutboundContractTest` | `test_tool_result_without_start_is_skipped` | 覆盖「内核事件 → 老事件。每条断言都对应经典界面真正读的字段」：tool result without start is skipped |
| 64 | `OutboundContractTest` | `test_turn_ended_emits_done` | 覆盖「内核事件 → 老事件。每条断言都对应经典界面真正读的字段」：turn ended emits done |
| 65 | `OutboundContractTest` | `test_turn_started_emits_conversation_first` | `conversation` 必须发，且要带头。 |
| 66 | `OutboundContractTest` | `test_unknown_kernel_event_is_ignored_not_raised` | 观察面纪律：翻译不认识的事件不能把事件流打断。 |
| 67 | `OutboundContractTest` | `test_usage_must_be_nested` | 用量嵌套在 `usage` 键下：经典界面读 `ev.usage.prompt_tokens`（`classic/js/chat/stream.js` 的 `handleGlobalSseEvent`）。 |
| 68 | `OutboundContractTest` | `test_user_confirm_multi_flag_passes_through` | 覆盖「内核事件 → 老事件。每条断言都对应经典界面真正读的字段」：user confirm multi flag passes through |
| 69 | `OutboundContractTest` | `test_vision_consent_keeps_plugin_confirmation_endpoint` | 视觉授权卡必须让前端 POST 到插件端点，而不是宿主 user-confirm。 |
| 70 | `OutboundContractTest` | `test_write_gate_confirm_id_does_not_fake_a_confirmation` | `confirm_id` 是写盘门控的二阶提交锁：门控给预览类工具的 成功结果挂上它，意思是"锁已建好，模型接着调提交工具并把 `confirm_id` 传回来"。 用户交互不发生在这一步（解锁入口是 `review_conclusion`）。 |
| 71 | `PluginEventTest` | `test_announce_broadcasts_to_channels` | 覆盖「插件事件出口：帧头固定、保留键拒绝、广播计数准确」：announce broadcasts to channels |
| 72 | `PluginEventTest` | `test_frame_rejects_reserved_and_bad_names` | 覆盖「插件事件出口：帧头固定、保留键拒绝、广播计数准确」：frame rejects reserved and bad names |
| 73 | `PluginEventTest` | `test_frame_shape_and_copy` | 覆盖「插件事件出口：帧头固定、保留键拒绝、广播计数准确」：frame shape and copy |
| 74 | `ResumeContractTest` | `test_cursor_prefers_header_then_query` | `Last-Event-ID`（浏览器自动带）优先于 `?last_event_id=`；非法值回落 -1。 |
| 75 | `ResumeContractTest` | `test_latest_seq_reports_global_log_end` | `latest_seq` 是全局最大坐标；空仓库返回 -1。 |
| 76 | `ResumeContractTest` | `test_replay_frames_carry_seq` | 回放的帧必须带坐标，否则浏览器重连时没有游标可用。 |
| 77 | `ResumeContractTest` | `test_replay_never_leaks_seq_into_frame_payloads` | `_seq` 是位置元数据，不该以原名出现在给前端的帧里（会污染契约）。 |
| 78 | `ResumeContractTest` | `test_replay_only_targets_given_channel` | 续传只补这一条连接：别的连接的队列不能被塞进历史。 |
| 79 | `ResumeContractTest` | `test_replay_respects_cursor` | `seq > after` 且不重复补游标那一帧。 |
| 80 | `ResumeContractTest` | `test_sse_id_line_is_emitted_for_seq_frames` | SSE 的 `id:` 行是浏览器重连带 `Last-Event-ID` 的唯一来源。 |
| 81 | `SubscriptionLifecycleTest` | `test_bus_subscription_reaches_channels` | 端到端：事件经真总线发布 → 翻译 → 到达连接队列。 |
| 82 | `SubscriptionLifecycleTest` | `test_dispose_is_idempotent` | 覆盖「适配层对事件总线的订阅必须按需，不能是常驻观察者」：dispose is idempotent |
| 83 | `SubscriptionLifecycleTest` | `test_no_subscription_without_clients` | 覆盖「适配层对事件总线的订阅必须按需，不能是常驻观察者」：no subscription without clients |
| 84 | `SubscriptionLifecycleTest` | `test_subscribe_on_first_client_and_release_on_last` | 覆盖「适配层对事件总线的订阅必须按需，不能是常驻观察者」：subscribe on first client and release on last |
| 85 | `UiBundleTest` | `test_each_model_call_opens_its_own_card` | 多趟往返时每回合各起一卡（工具前后各一张）。 |
| 86 | `UiBundleTest` | `test_inline_html_contains_all_five_scripts` | 漏注入 `image-lightbox.js` 会让 `window.AIA` 缺失 → 附件四条链路静默失效。 |
| 87 | `UiBundleTest` | `test_inline_html_has_no_placeholders_left` | 覆盖「素材与内联打包」：inline html has no placeholders left |
| 88 | `UiBundleTest` | `test_light_hljs_sheet_is_scoped` | 两套高亮配色同页共存，浅色那套必须限定在 `[data-ui-theme="light"]` 下。 |
| 89 | `UiBundleTest` | `test_llm_call_start_opens_a_step_card` | 步骤卡必须起得来。 |
| 90 | `UiBundleTest` | `test_plugin_event_bridges` | 插件事件经 DOM 事件交给插件；插件开关也派发 DOM 事件。 |
| 91 | `UiBundleTest` | `test_reasoning_stays_out_of_the_chat_area` | 思考内容不能出现在对话区（它属于右侧步骤卡）。 |
| 92 | `UiBundleTest` | `test_tool_tag_shows_final_state_immediately` | 工具结束时立刻写标签终态。 |
| 93 | `UsageSemanticsTest` | `test_put_overwrites_instead_of_accumulating` | 覆盖语义：连报两次累计值，第二次必须替换而不是相加。 |
| 94 | `UserConfirmRoundTripTest` | `test_agree_mints_approval_id_for_the_option` | 同意：结果是「同意」加宿主签发的 approval_id，并记下 option_id。 |
| 95 | `UserConfirmRoundTripTest` | `test_cancel_posts_empty_confirm_and_submits_nothing` | 模态的「取消」发空 `confirm`：不能把它当成一次用户发言送出去。 |
| 96 | `UserConfirmRoundTripTest` | `test_choice_is_filled_back_as_the_tool_result` | 直通：用户的选择被写成那次 `user_confirm` 调用的返回值，不是新用户发言。 |
| 97 | `UserConfirmRoundTripTest` | `test_confirm_id_and_text_together_do_both` | 两者同时给：门控解锁 + 选择回填（同一个端点的两类语义）。 |
| 98 | `UserConfirmRoundTripTest` | `test_confirm_text_does_not_answer_an_approval` | 选项文本不能冒充审批结果，待审批保持原样。 |
| 99 | `UserConfirmRoundTripTest` | `test_invalid_conversation_id_rejected` | 覆盖「确认的回路：用户在模态里选完，选择必须真的送到模型」：invalid conversation id rejected |
| 100 | `UserConfirmRoundTripTest` | `test_mesh_failure_reports_error_without_raising` | `mesh` 不可用时给结构化错误，不要抛——确认端点是 UI 的关键路径。 |
| 101 | `UserConfirmRoundTripTest` | `test_reject_returns_disagree_and_stores_nothing` | 驳回：结果是「不同意」，不签发通行证。 |
| 102 | `UserConfirmRoundTripTest` | `test_write_gate_confirm_id_still_works` | 带 `confirm_id` 的写盘确认走内核既有的门控解锁，不经 mesh。 |
| 103 | `WireHygieneTest` | `test_channel_emits_heartbeat_when_idle` | 空闲时发心跳（经典界面靠它判连接存活）；非 `data:` 行经典界面会安全忽略。 |
| 104 | `WireHygieneTest` | `test_cid_exempt_set_matches_contract` | 契约豁免的事件必须在前端先接住，否则会被静默丢掉。 |
| 105 | `WireHygieneTest` | `test_detach_stops_delivery` | 覆盖「传输层铁律：帧格式与 `conversation_id`」：detach stops delivery |
| 106 | `WireHygieneTest` | `test_every_frame_carries_valid_conversation_id` | 没带合法 cid 的帧会被经典界面整包静默丢弃（`classic/js/chat/stream.js` 的 `drainChatSseFromResponse`）。 |
| 107 | `WireHygieneTest` | `test_frame_without_cid_is_dropped_silently` | 入站事件没有 cid 时直接丢，不要造一个假 cid 塞给前端。 |
| 108 | `WireHygieneTest` | `test_frames_broadcast_to_every_channel` | 广播而非共享队列：两个标签页必须各自收到完整事件流。 |
| 109 | `WireHygieneTest` | `test_heartbeat_is_cid_exempt` | 覆盖「传输层铁律：帧格式与 `conversation_id`」：heartbeat is cid exempt |
| 110 | `WireHygieneTest` | `test_normalize_cid_matches_ui_rule` | 经典界面的规则是 `/^[A-Za-z0-9_-]{8,128}$/`（`classic/js/core/boot.js` 的 `normalizeConversationId`）。 |
| 111 | `WireHygieneTest` | `test_sse_payload_is_single_line_data_frame` | 帧格式必须是 `data: <单行 json>\n\n`（`classic/js/chat/stream.js` 的 `drainChatSseFromResponse`）。 |
| 112 | `WireHygieneTest` | `test_tool_script_mapping_covers_known_tools` | 工具名要翻成经典界面认识的 `script`，否则图标与中文名退化成默认。 |

## test_cli_shell.py

共 21 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ChatArgParsingTest` | `test_build_session_accepts_parsed_args` | 覆盖「入口参数在装配之前解析：缺配置时 `--help` 仍可用」：build session accepts parsed args |
| 2 | `ChatArgParsingTest` | `test_help_exits_before_building_app` | 覆盖「入口参数在装配之前解析：缺配置时 `--help` 仍可用」：help exits before building app |
| 3 | `ChatArgParsingTest` | `test_session_and_text_are_parsed` | 覆盖「入口参数在装配之前解析：缺配置时 `--help` 仍可用」：session and text are parsed |
| 4 | `ChatConfirmRoundTripTest` | `test_cli_suspension_survives_exit_for_web_answer` | 覆盖「端到端：壳层确认回调 → 模型凭同一 ID 提交（真实文件落盘）」：cli suspension survives exit for web answer |
| 5 | `ChatConfirmRoundTripTest` | `test_default_bucket_gate_cannot_confirm_named_session` | 反面：默认桶门控确认不了具名会话的预览。 |
| 6 | `ChatConfirmRoundTripTest` | `test_preview_tool_names_include_write_path_tools` | 覆盖「端到端：壳层确认回调 → 模型凭同一 ID 提交（真实文件落盘）」：preview tool names include write path tools |
| 7 | `ChatConfirmRoundTripTest` | `test_shell_confirm_releases_preview_and_commit_lands` | 覆盖「端到端：壳层确认回调 → 模型凭同一 ID 提交（真实文件落盘）」：shell confirm releases preview and commit lands |
| 8 | `ChatExitReleaseTest` | `test_main_prints_session_on_exit` | 覆盖「交互壳退出时释放会话运行态」：main prints session on exit |
| 9 | `ChatExitReleaseTest` | `test_main_releases_session_on_exit` | 覆盖「交互壳退出时释放会话运行态」：main releases session on exit |
| 10 | `ChatExitReleaseTest` | `test_released_session_reparses_clean` | 释放后同 cid 重新解析得到干净上下文（红灯 / 待 review 不残留）。 |
| 11 | `ChatGateWiringTest` | `test_build_session_returns_named_conversation` | 覆盖「壳层门控解析：必须是会话自己的门控，不是默认桶」：build session returns named conversation |
| 12 | `ChatGateWiringTest` | `test_build_session_uses_shared_runner_engine` | 覆盖「壳层门控解析：必须是会话自己的门控，不是默认桶」：build session uses shared runner engine |
| 13 | `ChatGateWiringTest` | `test_engine_runs_on_same_conversation_id` | 覆盖「壳层门控解析：必须是会话自己的门控，不是默认桶」：engine runs on same conversation id |
| 14 | `ChatGateWiringTest` | `test_gate_is_the_conversation_gate_not_default_bucket` | 覆盖「壳层门控解析：必须是会话自己的门控，不是默认桶」：gate is the conversation gate not default bucket |
| 15 | `ChatToolEventTest` | `test_success_is_not_reported_as_failure` | 覆盖「工具事件显示：成功是 tool_done，失败才是 tool_failed」：success is not reported as failure |
| 16 | `ExplicitReleaseTest` | `test_close_all_clears_registry` | 覆盖「会话上下文显式释放（不引入自动淘汰）」：close all clears registry |
| 17 | `ExplicitReleaseTest` | `test_release_does_not_touch_persisted_records` | 释放只丢进程内运行态：会话记录（事实源）不受影响。 |
| 18 | `ExplicitReleaseTest` | `test_release_drops_only_that_conversation` | 覆盖「会话上下文显式释放（不引入自动淘汰）」：release drops only that conversation |
| 19 | `ExplicitReleaseTest` | `test_release_unknown_and_blank_are_safe` | 覆盖「会话上下文显式释放（不引入自动淘汰）」：release unknown and blank are safe |
| 20 | `ExplicitReleaseTest` | `test_web_release_conversation_reduces_active_count` | 关闭会话标签释放内存，保留持久化的终止状态。 |
| 21 | `InvalidSessionCliTest` | `test_invalid_session_returns_clean_error` | 覆盖「A class whose instances are single test cases」：invalid session returns clean error |

## test_command_output_encoding.py

共 5 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `CommandOutputEncodingTest` | `test_background_ring_trim_keeps_character_boundary` | 覆盖「A class whose instances are single test cases」：background ring trim keeps character boundary |
| 2 | `CommandOutputEncodingTest` | `test_background_streams_normalize_legacy_and_utf8` | 覆盖「A class whose instances are single test cases」：background streams normalize legacy and utf8 |
| 3 | `CommandOutputEncodingTest` | `test_gb18030_byte_at_a_time` | 覆盖「A class whose instances are single test cases」：gb18030 byte at a time |
| 4 | `CommandOutputEncodingTest` | `test_stream_readers_keep_independent_decoders_and_raw_bytes` | 覆盖「A class whose instances are single test cases」：stream readers keep independent decoders and raw bytes |
| 5 | `CommandOutputEncodingTest` | `test_utf8_at_every_split_position` | 覆盖「A class whose instances are single test cases」：utf8 at every split position |

## test_command_tools.py

共 34 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `CancelKillsProcessTest` | `test_cancel_kills_the_child_process_and_returns_quickly` | 覆盖「停止要真的停子进程：只退出内核循环不够」：cancel kills the child process and returns quickly |
| 2 | `CancelWiringTest` | `test_scope_without_cancel_check_is_safe` | 没传入检查函数时 `canceled()` 必须是 False；检查函数自己出错必须把异常抛出去。 |
| 3 | `CancelWiringTest` | `test_tool_port_passes_the_cancel_check_into_the_scope` | 覆盖「停止检查必须从模块一路带到工具（装配层，不是工具自己猜）」：tool port passes the cancel check into the scope |
| 4 | `CommandSafetyUnitTest` | `test_blacklist_del_with_advice` | 覆盖「机制层单测」：blacklist del with advice |
| 5 | `CommandSafetyUnitTest` | `test_blacklist_disk_and_acl` | 覆盖「机制层单测」：blacklist disk and acl |
| 6 | `CommandSafetyUnitTest` | `test_blacklist_multiword` | 覆盖「机制层单测」：blacklist multiword |
| 7 | `CommandSafetyUnitTest` | `test_blacklist_nested_shell_wrappers` | 覆盖「机制层单测」：blacklist nested shell wrappers |
| 8 | `CommandSafetyUnitTest` | `test_blacklist_path_and_exe` | 覆盖「机制层单测」：blacklist path and exe |
| 9 | `CommandSafetyUnitTest` | `test_content_base64` | 覆盖「机制层单测」：content base64 |
| 10 | `CommandSafetyUnitTest` | `test_content_redirect_source` | 覆盖「机制层单测」：content redirect source |
| 11 | `CommandSafetyUnitTest` | `test_content_sed_i` | 覆盖「机制层单测」：content sed i |
| 12 | `CommandSafetyUnitTest` | `test_decode_output_gbk` | 覆盖「机制层单测」：decode output gbk |
| 13 | `CommandSafetyUnitTest` | `test_failed_shell_termination_preserves_registration_for_retry` | 覆盖「机制层单测」：failed shell termination preserves registration for retry |
| 14 | `CommandSafetyUnitTest` | `test_kill_scope_preserves_other_session_and_new_registration` | 覆盖「机制层单测」：kill scope preserves other session and new registration |
| 15 | `CommandSafetyUnitTest` | `test_process_registry_and_kill` | 覆盖「机制层单测」：process registry and kill |
| 16 | `CommandSafetyUnitTest` | `test_resolve_shell` | 覆盖「机制层单测」：resolve shell |
| 17 | `CommandSafetyUnitTest` | `test_safe_mode_chars` | 覆盖「机制层单测」：safe mode chars |
| 18 | `CommandSafetyUnitTest` | `test_sanitize_ansi_and_cr` | 覆盖「机制层单测」：sanitize ansi and cr |
| 19 | `CommandSafetyUnitTest` | `test_sanitize_blank_collapse_and_truncate` | 覆盖「机制层单测」：sanitize blank collapse and truncate |
| 20 | `CommandSafetyUnitTest` | `test_taskkill_timeout_keeps_pid_for_stop_retry` | 覆盖「机制层单测」：taskkill timeout keeps pid for stop retry |
| 21 | `CommandToolsTest` | `test_run_blacklisted` | 覆盖「工具层：run_command（经管道唯一入口）」：run blacklisted |
| 22 | `CommandToolsTest` | `test_run_blacklisted_even_safe_mode_off` | 覆盖「工具层：run_command（经管道唯一入口）」：run blacklisted even safe mode off |
| 23 | `CommandToolsTest` | `test_run_cwd` | 覆盖「工具层：run_command（经管道唯一入口）」：run cwd |
| 24 | `CommandToolsTest` | `test_run_echo` | 覆盖「工具层：run_command（经管道唯一入口）」：run echo |
| 25 | `CommandToolsTest` | `test_run_exit_code` | 覆盖「工具层：run_command（经管道唯一入口）」：run exit code |
| 26 | `CommandToolsTest` | `test_run_safe_mode_blocks_chars` | 覆盖「工具层：run_command（经管道唯一入口）」：run safe mode blocks chars |
| 27 | `CommandToolsTest` | `test_run_safe_mode_off_allows_chain` | 覆盖「工具层：run_command（经管道唯一入口）」：run safe mode off allows chain |
| 28 | `CommandToolsTest` | `test_run_script_content_check` | 覆盖「工具层：run_command（经管道唯一入口）」：run script content check |
| 29 | `CommandToolsTest` | `test_run_timeout_kills` | 覆盖「工具层：run_command（经管道唯一入口）」：run timeout kills |
| 30 | `PythonInlineTest` | `test_inline_cwd_and_restore` | 覆盖「工具层：python_inline（经管道唯一入口）」：inline cwd and restore |
| 31 | `PythonInlineTest` | `test_inline_exception_captured` | 覆盖「工具层：python_inline（经管道唯一入口）」：inline exception captured |
| 32 | `PythonInlineTest` | `test_inline_prints` | 覆盖「工具层：python_inline（经管道唯一入口）」：inline prints |
| 33 | `PythonInlineTest` | `test_inline_prints_push_progress` | 覆盖「工具层：python_inline（经管道唯一入口）」：inline prints push progress |
| 34 | `PythonInlineTest` | `test_inline_system_exit` | 覆盖「工具层：python_inline（经管道唯一入口）」：inline system exit |

## test_compaction_prefix.py

共 3 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `CompactionPrefixTest` | `test_compaction_request_stops_before_retained_round` | 覆盖「A class whose instances are single test cases」：compaction request stops before retained round |
| 2 | `CompactionPrefixTest` | `test_model_module_records_prefix_before_hook_tail` | 覆盖「A class whose instances are single test cases」：model module records prefix before hook tail |
| 3 | `CompactionPrefixTest` | `test_no_snapshot_falls_back_without_claiming_hit` | 覆盖「A class whose instances are single test cases」：no snapshot falls back without claiming hit |

## test_compaction_retention.py

共 4 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `CompactionRetentionTest` | `test_configured_width_falls_only_until_one_round_can_be_compacted` | 覆盖「A class whose instances are single test cases」：configured width falls only until one round can be compacted |
| 2 | `CompactionRetentionTest` | `test_consecutive_compactions_do_not_duplicate_summary_or_recent_rounds` | 覆盖「A class whose instances are single test cases」：consecutive compactions do not duplicate summary or recent rounds |
| 3 | `CompactionRetentionTest` | `test_one_round_is_the_floor_and_is_not_compacted` | 覆盖「A class whose instances are single test cases」：one round is the floor and is not compacted |
| 4 | `CompactionRetentionTest` | `test_summary_request_and_reassembly_keep_recent_five_once` | 覆盖「A class whose instances are single test cases」：summary request and reassembly keep recent five once |

## test_compaction_slots.py

共 3 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `CompactionSlotTest` | `test_instances_do_not_share_default_policy_or_summarizer` | 覆盖「A class whose instances are single test cases」：instances do not share default policy or summarizer |
| 2 | `CompactionSlotTest` | `test_replace_build_context_and_restore` | 覆盖「A class whose instances are single test cases」：replace build context and restore |
| 3 | `CompactionSlotTest` | `test_replace_summarize_and_policy` | 覆盖「A class whose instances are single test cases」：replace summarize and policy |

## test_concurrency.py

共 12 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `AICosplayRuntimeContentionTest` | `test_many_threads_keep_every_segment` | 覆盖「AI角色扮演运行时：多线程向同一会话入队不丢段、不重复、顺序可核」：many threads keep every segment |
| 2 | `ContextSourcesContentionTest` | `test_collect_sees_a_consistent_snapshot` | 覆盖「注入源注册表：并发注册/卸载后条目数与版本号仍然自洽」：collect sees a consistent snapshot |
| 3 | `ContextSourcesContentionTest` | `test_register_and_dispose_are_balanced` | 覆盖「注入源注册表：并发注册/卸载后条目数与版本号仍然自洽」：register and dispose are balanced |
| 4 | `LiveStateContentionTest` | `test_distinct_conversations_do_not_interfere` | 覆盖「实时状态：不同会话互不串写；同一会话的并发写不丢结构」：distinct conversations do not interfere |
| 5 | `LiveStateContentionTest` | `test_same_conversation_writes_stay_well_formed` | 覆盖「实时状态：不同会话互不串写；同一会话的并发写不丢结构」：same conversation writes stay well formed |
| 6 | `ModelCatalogContentionTest` | `test_provider_cache_is_keyed_by_entry_fingerprint` | 覆盖「模型目录：热替换期间快照不得混批，provider 缓存不得把旧实例交给新条目」：provider cache is keyed by entry fingerprint |
| 7 | `ModelCatalogContentionTest` | `test_snapshot_is_never_mixed_during_replacement` | 覆盖「模型目录：热替换期间快照不得混批，provider 缓存不得把旧实例交给新条目」：snapshot is never mixed during replacement |
| 8 | `PendingStoreContentionTest` | `test_capacity_is_never_exceeded` | 覆盖「预览快照仓库：上限、同路径去重、一次性消费在并发下仍成立」：capacity is never exceeded |
| 9 | `PendingStoreContentionTest` | `test_confirm_is_visible_to_concurrent_peek` | 覆盖「预览快照仓库：上限、同路径去重、一次性消费在并发下仍成立」：confirm is visible to concurrent peek |
| 10 | `PendingStoreContentionTest` | `test_records_snapshot_cannot_mutate_confirmed` | records 必须是深拷贝：浅拷贝会让调用方直接改掉真表的 confirmed。 |
| 11 | `PendingStoreContentionTest` | `test_same_path_keeps_exactly_one_latest` | 覆盖「预览快照仓库：上限、同路径去重、一次性消费在并发下仍成立」：same path keeps exactly one latest |
| 12 | `PendingStoreContentionTest` | `test_take_is_exactly_once` | 覆盖「预览快照仓库：上限、同路径去重、一次性消费在并发下仍成立」：take is exactly once |

## test_config_values.py

共 2 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ConfigValueFallbackTest` | `test_bad_numeric_values_fall_back_to_defaults` | 覆盖「A class whose instances are single test cases」：bad numeric values fall back to defaults |
| 2 | `ConfigValueFallbackTest` | `test_compression_threshold_coerces_bool_and_strings` | 覆盖「A class whose instances are single test cases」：compression threshold coerces bool and strings |

## test_context_assembly.py

共 189 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `AssemblyShape` | `test_assembles_appends_tail` | 覆盖「头部 + 对话 + 尾部，顺序固定」：assembles appends tail |
| 2 | `AssemblyShape` | `test_assembles_ignores_non_dict_tail` | 覆盖「头部 + 对话 + 尾部，顺序固定」：assembles ignores non dict tail |
| 3 | `AssemblyShape` | `test_assembles_is_detached_from_pipeline` | 覆盖「头部 + 对话 + 尾部，顺序固定」：assembles is detached from pipeline |
| 4 | `AssemblyShape` | `test_assembles_without_tail` | 覆盖「头部 + 对话 + 尾部，顺序固定」：assembles without tail |
| 5 | `AssemblyShape` | `test_covered_end_beyond_length` | 覆盖「头部 + 对话 + 尾部，顺序固定」：covered end beyond length |
| 6 | `AssemblyShape` | `test_covered_end_drops_prefix` | 覆盖「头部 + 对话 + 尾部，顺序固定」：covered end drops prefix |
| 7 | `AssemblyShape` | `test_covered_end_zero_keeps_all` | 覆盖「头部 + 对话 + 尾部，顺序固定」：covered end zero keeps all |
| 8 | `AssemblyShape` | `test_dialogue_keeps_fact_order` | 覆盖「头部 + 对话 + 尾部，顺序固定」：dialogue keeps fact order |
| 9 | `AssemblyShape` | `test_dialogue_with_tool_pair` | 覆盖「头部 + 对话 + 尾部，顺序固定」：dialogue with tool pair |
| 10 | `AssemblyShape` | `test_empty_everything` | 覆盖「头部 + 对话 + 尾部，顺序固定」：empty everything |
| 11 | `AssemblyShape` | `test_full_headers_come_first_in_order` | 覆盖「头部 + 对话 + 尾部，顺序固定」：full headers come first in order |
| 12 | `AssemblyShape` | `test_header_change_is_visible_immediately` | 覆盖「头部 + 对话 + 尾部，顺序固定」：header change is visible immediately |
| 13 | `AssemblyShape` | `test_headers_include_summaries_after_kb` | 覆盖「头部 + 对话 + 尾部，顺序固定」：headers include summaries after kb |
| 14 | `AssemblyShape` | `test_less_headers_still_ordered` | 覆盖「头部 + 对话 + 尾部，顺序固定」：less headers still ordered |
| 15 | `AssemblyShape` | `test_mode_chunk_never_in_assembly` | 覆盖「头部 + 对话 + 尾部，顺序固定」：mode chunk never in assembly |
| 16 | `AssemblyShape` | `test_set_dialogue_replaces_previous` | 覆盖「头部 + 对话 + 尾部，顺序固定」：set dialogue replaces previous |
| 17 | `AssemblyShape` | `test_summary_can_be_cleared` | 覆盖「头部 + 对话 + 尾部，顺序固定」：summary can be cleared |
| 18 | `AssemblyShape` | `test_summary_order_follows_input_order` | 覆盖「头部 + 对话 + 尾部，顺序固定」：summary order follows input order |
| 19 | `AssemblyShape` | `test_summary_replacement_takes_effect` | 覆盖「头部 + 对话 + 尾部，顺序固定」：summary replacement takes effect |
| 20 | `AssemblyShape` | `test_two_summaries_both_kept` | 覆盖「头部 + 对话 + 尾部，顺序固定」：two summaries both kept |
| 21 | `CompactionContext` | `test_instruction_appears_once` | 覆盖「压缩上下文：剔除本回合新输入与执行模式，末尾接 system 指令」：instruction appears once |
| 22 | `CompactionContext` | `test_instruction_is_last_and_user` | 覆盖「压缩上下文：剔除本回合新输入与执行模式，末尾接 system 指令」：instruction is last and user |
| 23 | `CompactionContext` | `test_mode_change_does_not_affect_request` | 覆盖「压缩上下文：剔除本回合新输入与执行模式，末尾接 system 指令」：mode change does not affect request |
| 24 | `CompactionContext` | `test_no_new_input_path` | 没有新输入时，尾部只有模式一条；压缩请求 = 整份剔掉它 + 指令。 |
| 25 | `CompactionContext` | `test_request_stops_before_retained_turns` | 覆盖「压缩上下文：剔除本回合新输入与执行模式，末尾接 system 指令」：request stops before retained turns |
| 26 | `CompactionContext` | `test_summary_present_in_head` | 覆盖「压缩上下文：剔除本回合新输入与执行模式，末尾接 system 指令」：summary present in head |
| 27 | `CompactionContext` | `test_system_field_is_carried` | `system` 字段与平常请求同一个值（留空即从第一条起就不同）。 |
| 28 | `CompactionContext` | `test_tool_path_request_shape` | 覆盖「压缩上下文：剔除本回合新输入与执行模式，末尾接 system 指令」：tool path request shape |
| 29 | `CompactionContext` | `test_tool_path_stops_after_compactable_chain` | 覆盖「压缩上下文：剔除本回合新输入与执行模式，末尾接 system 指令」：tool path stops after compactable chain |
| 30 | `CompactionContext` | `test_tools_are_forwarded` | 工具定义是前缀的一部分：摘要请求必须带上同一份。 |
| 31 | `CompactionContext` | `test_user_path_drops_mode` | 覆盖「压缩上下文：剔除本回合新输入与执行模式，末尾接 system 指令」：user path drops mode |
| 32 | `CompactionContext` | `test_user_path_drops_new_input` | 覆盖「压缩上下文：剔除本回合新输入与执行模式，末尾接 system 指令」：user path drops new input |
| 33 | `CompactionContext` | `test_user_path_request_shape` | 覆盖「压缩上下文：剔除本回合新输入与执行模式，末尾接 system 指令」：user path request shape |
| 34 | `CompactionLoop` | `test_below_threshold_no_request` | 覆盖「覆盖点推进、摘要累积、重拼后的请求」：below threshold no request |
| 35 | `CompactionLoop` | `test_compressed_count_matches_step` | 覆盖「覆盖点推进、摘要累积、重拼后的请求」：compressed count matches step |
| 36 | `CompactionLoop` | `test_covered_end_advances` | 覆盖「覆盖点推进、摘要累积、重拼后的请求」：covered end advances |
| 37 | `CompactionLoop` | `test_degenerate_summary_is_rejected` | 覆盖「覆盖点推进、摘要累积、重拼后的请求」：degenerate summary is rejected |
| 38 | `CompactionLoop` | `test_empty_dialogue_returns_none` | 覆盖「覆盖点推进、摘要累积、重拼后的请求」：empty dialogue returns none |
| 39 | `CompactionLoop` | `test_no_context_returns_none` | 覆盖「覆盖点推进、摘要累积、重拼后的请求」：no context returns none |
| 40 | `CompactionLoop` | `test_no_summarize_fn_returns_none` | 覆盖「覆盖点推进、摘要累积、重拼后的请求」：no summarize fn returns none |
| 41 | `CompactionLoop` | `test_pending_does_not_enter_range` | 覆盖「覆盖点推进、摘要累积、重拼后的请求」：pending does not enter range |
| 42 | `CompactionLoop` | `test_provider_failure_is_released` | 覆盖「覆盖点推进、摘要累积、重拼后的请求」：provider failure is released |
| 43 | `CompactionLoop` | `test_reassembled_request_shape` | 覆盖「覆盖点推进、摘要累积、重拼后的请求」：reassembled request shape |
| 44 | `CompactionLoop` | `test_report_keys` | 覆盖「覆盖点推进、摘要累积、重拼后的请求」：report keys |
| 45 | `CompactionLoop` | `test_restore_from_events_rebuilds_state` | 覆盖「覆盖点推进、摘要累积、重拼后的请求」：restore from events rebuilds state |
| 46 | `CompactionLoop` | `test_restore_ignores_backwards_covered_end` | 覆盖「覆盖点推进、摘要累积、重拼后的请求」：restore ignores backwards covered end |
| 47 | `CompactionLoop` | `test_restore_ignores_other_events` | 覆盖「覆盖点推进、摘要累积、重拼后的请求」：restore ignores other events |
| 48 | `CompactionLoop` | `test_second_compaction_replaces_summary` | 覆盖「覆盖点推进、摘要累积、重拼后的请求」：second compaction replaces summary |
| 49 | `CompactionLoop` | `test_summary_is_single_current_body` | 覆盖「覆盖点推进、摘要累积、重拼后的请求」：summary is single current body |
| 50 | `CompactionLoop` | `test_summary_messages_are_user_checkpoint` | 覆盖「覆盖点推进、摘要累积、重拼后的请求」：summary messages are user checkpoint |
| 51 | `CompactionLoop` | `test_summary_text_comes_from_model` | 覆盖「覆盖点推进、摘要累积、重拼后的请求」：summary text comes from model |
| 52 | `CompactionLoop` | `test_summary_text_is_current_body` | 覆盖「覆盖点推进、摘要累积、重拼后的请求」：summary text is current body |
| 53 | `CompactionLoop` | `test_view_messages_drops_covered` | 覆盖「覆盖点推进、摘要累积、重拼后的请求」：view messages drops covered |
| 54 | `Invariants` | `test_every_request_ends_with_instruction` | 覆盖「任何一条压缩请求都必须满足的硬约束」：every request ends with instruction |
| 55 | `Invariants` | `test_every_request_has_all_kb` | 覆盖「任何一条压缩请求都必须满足的硬约束」：every request has all kb |
| 56 | `Invariants` | `test_every_request_has_all_skills` | 覆盖「任何一条压缩请求都必须满足的硬约束」：every request has all skills |
| 57 | `Invariants` | `test_every_request_has_system_prompt` | 覆盖「任何一条压缩请求都必须满足的硬约束」：every request has system prompt |
| 58 | `Invariants` | `test_head_prefix_is_identical_across_requests` | 覆盖「任何一条压缩请求都必须满足的硬约束」：head prefix is identical across requests |
| 59 | `Invariants` | `test_instruction_text_is_stable` | 覆盖「任何一条压缩请求都必须满足的硬约束」：instruction text is stable |
| 60 | `Invariants` | `test_no_request_has_mode` | 覆盖「任何一条压缩请求都必须满足的硬约束」：no request has mode |
| 61 | `Invariants` | `test_summaries_survive_every_request` | 覆盖「任何一条压缩请求都必须满足的硬约束」：summaries survive every request |
| 62 | `LayoutFromMessages` | `test_dialogue_starts_at_the_first_user` | 覆盖「兜底口径：没有装配快照的旧会话也分层（按位置切段）」：dialogue starts at the first user |
| 63 | `LayoutFromMessages` | `test_empty_input` | 覆盖「兜底口径：没有装配快照的旧会话也分层（按位置切段）」：empty input |
| 64 | `LayoutFromMessages` | `test_given_system_text_is_used_and_not_double_counted` | 覆盖「兜底口径：没有装配快照的旧会话也分层（按位置切段）」：given system text is used and not double counted |
| 65 | `LayoutFromMessages` | `test_head_first_message_is_the_system_prompt` | 覆盖「兜底口径：没有装配快照的旧会话也分层（按位置切段）」：head first message is the system prompt |
| 66 | `LayoutFromMessages` | `test_last_head_message_is_the_summary` | 覆盖「兜底口径：没有装配快照的旧会话也分层（按位置切段）」：last head message is the summary |
| 67 | `LayoutFromMessages` | `test_mode_is_split_out` | 覆盖「兜底口径：没有装配快照的旧会话也分层（按位置切段）」：mode is split out |
| 68 | `LayoutFromMessages` | `test_mode_not_counted_as_dialogue` | 覆盖「兜底口径：没有装配快照的旧会话也分层（按位置切段）」：mode not counted as dialogue |
| 69 | `LayoutFromMessages` | `test_no_mode_means_no_mode_segment` | 覆盖「兜底口径：没有装配快照的旧会话也分层（按位置切段）」：no mode means no mode segment |
| 70 | `LayoutFromMessages` | `test_remaining_is_last` | 覆盖「兜底口径：没有装配快照的旧会话也分层（按位置切段）」：remaining is last |
| 71 | `LayoutFromMessages` | `test_total_equals_segments_sum` | 覆盖「兜底口径：没有装配快照的旧会话也分层（按位置切段）」：total equals segments sum |
| 72 | `LayoutPayload` | `test_budget_never_below_used` | 覆盖「快照载荷：段 + 剩余容量 + 预算」：budget never below used |
| 73 | `LayoutPayload` | `test_last_segment_is_remaining` | 覆盖「快照载荷：段 + 剩余容量 + 预算」：last segment is remaining |
| 74 | `LayoutPayload` | `test_no_tail_means_no_mode_segment` | 覆盖「快照载荷：段 + 剩余容量 + 预算」：no tail means no mode segment |
| 75 | `LayoutPayload` | `test_payload_shape` | 覆盖「快照载荷：段 + 剩余容量 + 预算」：payload shape |
| 76 | `LayoutPayload` | `test_pct_sums_to_100` | 覆盖「快照载荷：段 + 剩余容量 + 预算」：pct sums to 100 |
| 77 | `LayoutPayload` | `test_tail_becomes_mode_segment` | 覆盖「快照载荷：段 + 剩余容量 + 预算」：tail becomes mode segment |
| 78 | `LayoutPayload` | `test_total_matches_segments_minus_remaining` | 覆盖「快照载荷：段 + 剩余容量 + 预算」：total matches segments minus remaining |
| 79 | `LayoutWithHead` | `test_dialogue_does_not_include_head` | 覆盖「兜底带装配出来的头部：能分清 Skills / 知识库 / 摘要」：dialogue does not include head |
| 80 | `LayoutWithHead` | `test_mode_splits_from_dialogue` | 覆盖「兜底带装配出来的头部：能分清 Skills / 知识库 / 摘要」：mode splits from dialogue |
| 81 | `LayoutWithHead` | `test_plugin_segments_are_one_row_each` | 同一插件两段各成一行，段名与数量都按描述来。 |
| 82 | `LayoutWithHead` | `test_same_key_and_label_are_merged_in_layout` | 同一插件同一段名的多条消息只显示一行；count 取来源自报总数。 |
| 83 | `LayoutWithHead` | `test_total_equals_sum_without_remaining` | 覆盖「兜底带装配出来的头部：能分清 Skills / 知识库 / 摘要」：total equals sum without remaining |
| 84 | `LayoutWithHead` | `test_without_head_falls_back_to_position` | 不传 head：只能按位置猜，插件段落一律归到摘要之后的那一堆。 |
| 85 | `MaskIsHard` | `test_excerpt_never_touches_the_masked_tail` | 覆盖「遮盖的轮一律原样保留；压缩只在它前面发生」：excerpt never touches the masked tail |
| 86 | `MaskIsHard` | `test_excerpt_starts_at_zero` | 覆盖「遮盖的轮一律原样保留；压缩只在它前面发生」：excerpt starts at zero |
| 87 | `MaskIsHard` | `test_region_excludes_every_system_message` | 压缩区域落在对话段里，一条 system 都不含。 |
| 88 | `MaskIsHard` | `test_region_tool_chain_closed` | 覆盖「遮盖的轮一律原样保留；压缩只在它前面发生」：region tool chain closed |
| 89 | `MaskIsHard` | `test_single_turn_is_the_uncompressible_floor` | 只有 1 轮：压不动，保留这一轮并返回空区间。 |
| 90 | `MaskSurvivesOverflow` | `test_adaptive_retention_invariant_over_random_shapes` | 随机形态：保留数在 1..配置值之间，压缩绝不越过一轮底线。 |
| 91 | `MaskSurvivesOverflow` | `test_masked_last_turn_stays_when_it_is_huge` | 核心：末尾那一回合自己就吃满预算，仍然不许压它。 |
| 92 | `MaskSurvivesOverflow` | `test_reserve_two_keeps_two_turns` | 覆盖「内层管线：超阈值时保留宽度逐级收缩，但始终至少保留一轮」：reserve two keeps two turns |
| 93 | `MaskSurvivesOverflow` | `test_reserve_zero_is_lifted_to_one` | 覆盖「内层管线：超阈值时保留宽度逐级收缩，但始终至少保留一轮」：reserve zero is lifted to one |
| 94 | `MaskSurvivesOverflow` | `test_retention_drops_until_one_early_turn_is_available` | 覆盖「内层管线：超阈值时保留宽度逐级收缩，但始终至少保留一轮」：retention drops until one early turn is available |
| 95 | `MaskSurvivesOverflow` | `test_retention_never_drops_below_one` | 覆盖「内层管线：超阈值时保留宽度逐级收缩，但始终至少保留一轮」：retention never drops below one |
| 96 | `MaskSurvivesOverflow` | `test_single_turn_is_never_compacted_by_the_compactor` | 只有一轮时逐级尝试到 1 仍是空区间，不越界压缩近场。 |
| 97 | `OrdinaryRequestNeverRewritesHistory` | `test_adding_a_turn_does_not_touch_earlier_messages` | 加一轮 → 前缀逐字节不变（只有末尾多出来）。 |
| 98 | `OrdinaryRequestNeverRewritesHistory` | `test_compression_only_drops_a_prefix` | 压缩之后对话段 = 原序列的一个后缀（不是被改写过的版本）。 |
| 99 | `OrdinaryRequestNeverRewritesHistory` | `test_tool_traffic_survives_set_dialogue` | 覆盖「普通请求只做追加：已发过的消息逐字节不变（改中间一条 = 缓存从那里起全废）」：tool traffic survives set dialogue |
| 100 | `PluginSegmentCountAlignmentTest` | `test_collect_segments_counts_match_items` | 覆盖「段与自报数量必须逐条对齐：错位是静默的，只在浮层上显示成离谱的数字」：collect segments counts match items |
| 101 | `PluginSegmentCountAlignmentTest` | `test_missing_reported_count_falls_back_to_one` | 覆盖「段与自报数量必须逐条对齐：错位是静默的，只在浮层上显示成离谱的数字」：missing reported count falls back to one |
| 102 | `PluginSegmentCountAlignmentTest` | `test_short_count_table_does_not_borrow_neighbours` | 数量表比来源表短时，多出来的段按自身条数算，不拿别的段的数字。 |
| 103 | `PluginSegmentsImmutableTest` | `test_assignment_is_rejected` | 覆盖「B1：`PluginSegments` 入口即冻结（传 list 也存成 tuple，改原列表不…」：assignment is rejected |
| 104 | `PluginSegmentsImmutableTest` | `test_containers_are_tuples` | 覆盖「B1：`PluginSegments` 入口即冻结（传 list 也存成 tuple，改原列表不…」：containers are tuples |
| 105 | `PluginSegmentsImmutableTest` | `test_source_lists_are_copied` | 覆盖「B1：`PluginSegments` 入口即冻结（传 list 也存成 tuple，改原列表不…」：source lists are copied |
| 106 | `PluginSegmentsImmutableTest` | `test_tuple_containers_reject_mutation` | 覆盖「B1：`PluginSegments` 入口即冻结（传 list 也存成 tuple，改原列表不…」：tuple containers reject mutation |
| 107 | `PluginSegmentsImmutableTest` | `test_wrong_arity_is_rejected_loudly` | 覆盖「B1：`PluginSegments` 入口即冻结（传 list 也存成 tuple，改原列表不…」：wrong arity is rejected loudly |
| 108 | `RandomShapeInvariants` | `test_compaction_range_never_splits_a_turn` | ① 压缩区间首尾都必须落在用户轮边界上。 |
| 109 | `RandomShapeInvariants` | `test_compaction_range_tool_chain_always_closed` | ② 压缩区间内的工具链必须闭合（否则切出残链）。 |
| 110 | `ReasoningReplayBudgetTest` | `test_config_default_matches_constant` | 覆盖「思维链回传预算：三种取值的行为与统计口径」：config default matches constant |
| 111 | `ReasoningReplayBudgetTest` | `test_dialogue_segment_uses_the_budget` | 覆盖「思维链回传预算：三种取值的行为与统计口径」：dialogue segment uses the budget |
| 112 | `ReasoningReplayBudgetTest` | `test_messages_clip_does_not_mutate_input` | 覆盖「思维链回传预算：三种取值的行为与统计口径」：messages clip does not mutate input |
| 113 | `ReasoningReplayBudgetTest` | `test_negative_keeps_everything` | 覆盖「思维链回传预算：三种取值的行为与统计口径」：negative keeps everything |
| 114 | `ReasoningReplayBudgetTest` | `test_positive_keeps_both_ends_and_marks_the_gap` | 覆盖「思维链回传预算：三种取值的行为与统计口径」：positive keeps both ends and marks the gap |
| 115 | `ReasoningReplayBudgetTest` | `test_short_text_untouched` | 覆盖「思维链回传预算：三种取值的行为与统计口径」：short text untouched |
| 116 | `ReasoningReplayBudgetTest` | `test_zero_drops_everything` | 覆盖「思维链回传预算：三种取值的行为与统计口径」：zero drops everything |
| 117 | `RemainingCapacityTest` | `test_budget_zero_would_make_remaining_zero` | 不传预算（= 老装配点的行为）剩余容量就是 0 —— 这条守着别再退回去。 |
| 118 | `RemainingCapacityTest` | `test_old_snapshot_is_rescaled_on_read` | 事件里那份 `budget=已用` 的旧快照，渲染时按当前预算补正。 |
| 119 | `RemainingCapacityTest` | `test_overlay_merges_same_key_and_label` | 刷新时的插件段重算也要按 key+label 合并，不能绕过管线再拆成两行。 |
| 120 | `RemainingCapacityTest` | `test_rescale_falls_back_when_budget_unknown` | 拿不到预算时按"已用"归一（不再更差），段序与字段不变。 |
| 121 | `RemainingCapacityTest` | `test_snapshot_carries_the_budget` | 覆盖「「剩余容量」按压缩阈值算，不是按"已用"算 —— 否则界面那条永远是 0%」：snapshot carries the budget |
| 122 | `SegmentCountSemantics` | `test_dialogue_counts_user_turns_not_messages` | 覆盖「`count` 的计「个」口径按段定：头部按 system 条数，对话按用户轮数」：dialogue counts user turns not messages |
| 123 | `SegmentCountSemantics` | `test_layout_from_messages_counts_turns_too` | 覆盖「`count` 的计「个」口径按段定：头部按 system 条数，对话按用户轮数」：layout from messages counts turns too |
| 124 | `SegmentCountSemantics` | `test_system_prompt_counts_messages` | 覆盖「`count` 的计「个」口径按段定：头部按 system 条数，对话按用户轮数」：system prompt counts messages |
| 125 | `SegmentFieldParity` | `test_both_paths_expose_the_same_fields` | 覆盖「分段快照（内核事件）与兜底重算（适配层）必须给同一套字段」：both paths expose the same fields |
| 126 | `SegmentFieldParity` | `test_layout_event_forwards_every_field` | 适配层转发分段事件时不筛字段（白名单漏一个 = 前端少一样东西）。 |
| 127 | `SegmentKeysAndCounts` | `test_keys_and_labels` | 覆盖「段 key 与数量口径：插件段一律 `plugin:<插件名>`」：keys and labels |
| 128 | `SegmentKeysAndCounts` | `test_plugin_may_declare_more_than_one_segment` | 同一插件两段：数量按位置对上，不会互相覆盖。 |
| 129 | `SegmentOrderMatchesAssembly` | `test_header_order_is_system_plugins_summary` | 覆盖「分层顺序必须逐条对齐装配顺序 —— 前端就按这个顺序画」：header order is system plugins summary |
| 130 | `SegmentOrderMatchesAssembly` | `test_layout_payload_keeps_the_same_order` | 覆盖「分层顺序必须逐条对齐装配顺序 —— 前端就按这个顺序画」：layout payload keeps the same order |
| 131 | `SegmentOrderMatchesAssembly` | `test_segment_order_matches_header_order` | 覆盖「分层顺序必须逐条对齐装配顺序 —— 前端就按这个顺序画」：segment order matches header order |
| 132 | `SegmentOrderMatchesAssembly` | `test_summary_sits_before_dialogue` | 覆盖「分层顺序必须逐条对齐装配顺序 —— 前端就按这个顺序画」：summary sits before dialogue |
| 133 | `SegmentTokens` | `test_dialogue_split_into_two_segments` | 覆盖「逐段统计与段名」：dialogue split into two segments |
| 134 | `SegmentTokens` | `test_segments_sum_equals_assembled_total` | 关键一致性：分段之和 == 装配出来的消息总量（同估算器）。 |
| 135 | `SegmentTokens` | `test_summary_segment_counts_both_summaries` | 覆盖「逐段统计与段名」：summary segment counts both summaries |
| 136 | `SegmentTokens` | `test_system_segment_matches_its_message` | 覆盖「逐段统计与段名」：system segment matches its message |
| 137 | `SkillInjectionIntoRequest` | `test_empty_segments_leave_head_empty` | 覆盖「Skills 作为插件段落注入：顺序、压缩请求同源、整体重建」：empty segments leave head empty |
| 138 | `SkillInjectionIntoRequest` | `test_plugin_segments_are_not_duplicated_across_passes` | `set_plugin_segments` 是整体重建：多跑几趟不会累积。 |
| 139 | `SkillInjectionIntoRequest` | `test_plugin_segments_sit_after_system_prompt` | 覆盖「Skills 作为插件段落注入：顺序、压缩请求同源、整体重建」：plugin segments sit after system prompt |
| 140 | `SkillInjectionIntoRequest` | `test_plugin_segments_used_by_compaction_request` | 插件段落属头部：压缩请求必须带上同一份。 |
| 141 | `SkillInjectionIntoRequest` | `test_segment_stats_follow_the_plugin` | 分段统计里两段都挂在插件名下，段名与数量由插件给。 |
| 142 | `SkillInjectionIntoRequest` | `test_summary_sits_after_plugin_segments` | 覆盖「Skills 作为插件段落注入：顺序、压缩请求同源、整体重建」：summary sits after plugin segments |
| 143 | `SkillProgressiveDisclosure` | `test_auto_load_empty_when_no_auto_load_dir` | 覆盖「清单只给名字 + 描述；常驻 Skills 给正文；普通 Skills 正文不进上下文」：auto load empty when no auto load dir |
| 144 | `SkillProgressiveDisclosure` | `test_auto_load_excludes_normal_skills` | 覆盖「清单只给名字 + 描述；常驻 Skills 给正文；普通 Skills 正文不进上下文」：auto load excludes normal skills |
| 145 | `SkillProgressiveDisclosure` | `test_auto_load_messages_carry_bodies` | 覆盖「清单只给名字 + 描述；常驻 Skills 给正文；普通 Skills 正文不进上下文」：auto load messages carry bodies |
| 146 | `SkillProgressiveDisclosure` | `test_registry_excludes_auto_load_skill` | 覆盖「清单只给名字 + 描述；常驻 Skills 给正文；普通 Skills 正文不进上下文」：registry excludes auto load skill |
| 147 | `SkillProgressiveDisclosure` | `test_registry_excludes_skill_bodies` | 覆盖「清单只给名字 + 描述；常驻 Skills 给正文；普通 Skills 正文不进上下文」：registry excludes skill bodies |
| 148 | `SkillProgressiveDisclosure` | `test_registry_is_absent_when_no_skills` | 覆盖「清单只给名字 + 描述；常驻 Skills 给正文；普通 Skills 正文不进上下文」：registry is absent when no skills |
| 149 | `SkillProgressiveDisclosure` | `test_registry_lists_names_and_descriptions` | 覆盖「清单只给名字 + 描述；常驻 Skills 给正文；普通 Skills 正文不进上下文」：registry lists names and descriptions |
| 150 | `SkillProgressiveDisclosure` | `test_skillsr_lists_normal_skills_only` | 覆盖「清单只给名字 + 描述；常驻 Skills 给正文；普通 Skills 正文不进上下文」：skillsr lists normal skills only |
| 151 | `SourceOrderDeclaration` | `test_kernel_pipeline_follows_the_same_order` | 真管线：Skills 两段 → 知识库 → 摘要 → 对话。 |
| 152 | `SourceOrderDeclaration` | `test_no_rank_sorts_last` | 没有位次的（应用级来源，不属于任何插件）排在插件段之后。 |
| 153 | `SourceOrderDeclaration` | `test_rank_beats_registration` | 先注册知识库（位次 1）、后注册 Skills（位次 0），组装仍是 Skills 在前。 |
| 154 | `SourceOrderDeclaration` | `test_same_rank_keeps_registration_order` | 覆盖「注入源的组装顺序：插件段按插件清单位次排，注册先后不影响结果」：same rank keeps registration order |
| 155 | `StripRules` | `test_empty` | 覆盖「`_context_without_new_input` / `strip_mode_tail`…」：empty |
| 156 | `StripRules` | `test_empty_mode_note_and_no_marker` | 覆盖「`_context_without_new_input` / `strip_mode_tail`…」：empty mode note and no marker |
| 157 | `StripRules` | `test_kb_never_stripped` | 覆盖「`_context_without_new_input` / `strip_mode_tail`…」：kb never stripped |
| 158 | `StripRules` | `test_mode_in_the_middle_untouched` | 覆盖「`_context_without_new_input` / `strip_mode_tail`…」：mode in the middle untouched |
| 159 | `StripRules` | `test_mode_removed_by_exact_text` | 覆盖「`_context_without_new_input` / `strip_mode_tail`…」：mode removed by exact text |
| 160 | `StripRules` | `test_mode_removed_by_marker_fallback` | 覆盖「`_context_without_new_input` / `strip_mode_tail`…」：mode removed by marker fallback |
| 161 | `StripRules` | `test_new_input_removed_before_mode` | 覆盖「`_context_without_new_input` / `strip_mode_tail`…」：new input removed before mode |
| 162 | `StripRules` | `test_new_input_removed_when_last` | 覆盖「`_context_without_new_input` / `strip_mode_tail`…」：new input removed when last |
| 163 | `StripRules` | `test_non_dict_entry` | 覆盖「`_context_without_new_input` / `strip_mode_tail`…」：non dict entry |
| 164 | `StripRules` | `test_only_last_user_removed` | 覆盖「`_context_without_new_input` / `strip_mode_tail`…」：only last user removed |
| 165 | `StripRules` | `test_previous_reply_is_kept` | 覆盖「`_context_without_new_input` / `strip_mode_tail`…」：previous reply is kept |
| 166 | `StripRules` | `test_summary_never_stripped` | 覆盖「`_context_without_new_input` / `strip_mode_tail`…」：summary never stripped |
| 167 | `StripRules` | `test_system_prompt_never_stripped` | 覆盖「`_context_without_new_input` / `strip_mode_tail`…」：system prompt never stripped |
| 168 | `StripRules` | `test_tool_result_is_kept` | 覆盖「`_context_without_new_input` / `strip_mode_tail`…」：tool result is kept |
| 169 | `StripRules` | `test_two_trailing_systems_both_stripped` | 覆盖「`_context_without_new_input` / `strip_mode_tail`…」：two trailing systems both stripped |
| 170 | `TailShape` | `test_mode_is_last` | 覆盖「尾部 = 本回合新输入 + 执行模式（模式永远最后）」：mode is last |
| 171 | `TailShape` | `test_mode_is_system_role` | 覆盖「尾部 = 本回合新输入 + 执行模式（模式永远最后）」：mode is system role |
| 172 | `TailShape` | `test_mode_swap_changes_only_the_last_entry` | 覆盖「尾部 = 本回合新输入 + 执行模式（模式永远最后）」：mode swap changes only the last entry |
| 173 | `TailShape` | `test_mode_text_is_exact` | 覆盖「尾部 = 本回合新输入 + 执行模式（模式永远最后）」：mode text is exact |
| 174 | `TailShape` | `test_neither` | 覆盖「尾部 = 本回合新输入 + 执行模式（模式永远最后）」：neither |
| 175 | `TailShape` | `test_new_input_is_user_role` | 覆盖「尾部 = 本回合新输入 + 执行模式（模式永远最后）」：new input is user role |
| 176 | `TailShape` | `test_no_mode_means_input_is_last` | 覆盖「尾部 = 本回合新输入 + 执行模式（模式永远最后）」：no mode means input is last |
| 177 | `TailShape` | `test_no_new_input_means_mode_follows_dialogue` | 覆盖「尾部 = 本回合新输入 + 执行模式（模式永远最后）」：no new input means mode follows dialogue |
| 178 | `TailShape` | `test_plan_mode_text_is_exact` | 覆盖「尾部 = 本回合新输入 + 执行模式（模式永远最后）」：plan mode text is exact |
| 179 | `TailShape` | `test_tool_result_tail` | 覆盖「尾部 = 本回合新输入 + 执行模式（模式永远最后）」：tool result tail |
| 180 | `TurnAtomicity` | `test_floor_before_first_user` | 覆盖「轮边界的定位与向下取整」：floor before first user |
| 181 | `TurnAtomicity` | `test_floor_beyond_end` | 覆盖「轮边界的定位与向下取整」：floor beyond end |
| 182 | `TurnAtomicity` | `test_floor_inside_turn_goes_back` | 覆盖「轮边界的定位与向下取整」：floor inside turn goes back |
| 183 | `TurnAtomicity` | `test_floor_on_boundary_is_identity` | 覆盖「轮边界的定位与向下取整」：floor on boundary is identity |
| 184 | `TurnAtomicity` | `test_is_boundary` | 覆盖「轮边界的定位与向下取整」：is boundary |
| 185 | `TurnAtomicity` | `test_tool_chain_balanced_missing_result` | 覆盖「轮边界的定位与向下取整」：tool chain balanced missing result |
| 186 | `TurnAtomicity` | `test_tool_chain_balanced_ok` | 覆盖「轮边界的定位与向下取整」：tool chain balanced ok |
| 187 | `TurnAtomicity` | `test_tool_chain_balanced_orphan_result` | 覆盖「轮边界的定位与向下取整」：tool chain balanced orphan result |
| 188 | `TurnAtomicity` | `test_turn_spans` | 覆盖「轮边界的定位与向下取整」：turn spans |
| 189 | `TurnAtomicity` | `test_turn_starts` | 覆盖「轮边界的定位与向下取整」：turn starts |

## test_context_config_wiring.py

共 4 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ContextFactoryCarriesEveryContextSettingTest` | `test_compactor_gets_the_configured_retention_width` | 覆盖「`_default_context_factory` 必须把 [context] 的每一项都传给…」：compactor gets the configured retention width |
| 2 | `ContextFactoryCarriesEveryContextSettingTest` | `test_factory_passes_every_pipeline_setting` | 覆盖「`_default_context_factory` 必须把 [context] 的每一项都传给…」：factory passes every pipeline setting |
| 3 | `ContextFactoryCarriesEveryContextSettingTest` | `test_pipeline_gets_the_configured_values` | 覆盖「`_default_context_factory` 必须把 [context] 的每一项都传给…」：pipeline gets the configured values |
| 4 | `SegmentEventCarriesTheWindowTest` | `test_event_has_window_and_budget` | 覆盖「分段快照必须带上模型窗口：界面按它算占用率」：event has window and budget |

## test_context_dump.py

共 3 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ContextDumpTest` | `test_missing_conversation_is_an_error` | 覆盖「A class whose instances are single test cases」：missing conversation is an error |
| 2 | `ContextDumpTest` | `test_snapshot_reports_todo_progress_when_list_exists` | 覆盖「A class whose instances are single test cases」：snapshot reports todo progress when list exists |
| 3 | `ContextDumpTest` | `test_snapshot_uses_real_assembly_and_does_not_call_model` | 覆盖「A class whose instances are single test cases」：snapshot uses real assembly and does not call model |

## test_context_dump_skill.py

共 1 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ContextDumpSkillTest` | `test_skill_is_listed_and_readable` | 覆盖「A class whose instances are single test cases」：skill is listed and readable |

## test_context_hooks.py

共 3 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ContextAssemblyHooksTest` | `test_hook_receives_full_context_and_can_replace_it` | 覆盖「A class whose instances are single test cases」：hook receives full context and can replace it |
| 2 | `ContextAssemblyHooksTest` | `test_hooks_run_in_order` | 覆盖「A class whose instances are single test cases」：hooks run in order |
| 3 | `ContextAssemblyHooksTest` | `test_invalid_result_is_ignored` | 覆盖「A class whose instances are single test cases」：invalid result is ignored |

## test_context_pipeline.py

共 18 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ChunksAndFlattenTest` | `test_flat_messages_to_user_rounds` | 覆盖「数据模型与展平」：flat messages to user rounds |
| 2 | `ChunksAndFlattenTest` | `test_round_and_chunk_append_semantics` | 覆盖「数据模型与展平」：round and chunk append semantics |
| 3 | `ChunksAndFlattenTest` | `test_seven_chunks_order_and_add` | 覆盖「数据模型与展平」：seven chunks order and add |
| 4 | `DefaultConfigValues` | `test_compactor_signature_matches_config` | 覆盖「配置默认值与机制层常量必须一致（三处口径：config.py / 管线常量 / 压缩器签名）」：compactor signature matches config |
| 5 | `DefaultConfigValues` | `test_other_context_defaults` | 断言代码默认值：读一个不存在的文件，本地 config.ini 改成什么都不影响。 |
| 6 | `DefaultConfigValues` | `test_summary_token_threshold_default` | 覆盖「配置默认值与机制层常量必须一致（三处口径：config.py / 管线常量 / 压缩器签名）」：summary token threshold default |
| 7 | `ExcerptTest` | `test_adjust_back_extends_over_tool_chain` | 覆盖「摘要取段与工具链完整性」：adjust back extends over tool chain |
| 8 | `ExcerptTest` | `test_adjust_extends_end_for_open_results` | 覆盖「摘要取段与工具链完整性」：adjust extends end for open results |
| 9 | `MaxPassesConfigTest` | `test_app_carries_the_value` | 覆盖「`[agent] max_passes`：一回合的操作次数上限，可配」：app carries the value |
| 10 | `MaxPassesConfigTest` | `test_bad_value_falls_back` | 写错不该让回合跑不起来：非法值回落默认，0/负数按 1。 |
| 11 | `MaxPassesConfigTest` | `test_config_value_wins` | 覆盖「`[agent] max_passes`：一回合的操作次数上限，可配」：config value wins |
| 12 | `MaxPassesConfigTest` | `test_default_is_64` | 覆盖「`[agent] max_passes`：一回合的操作次数上限，可配」：default is 64 |
| 13 | `MaxPassesConfigTest` | `test_engine_carries_the_value` | 覆盖「`[agent] max_passes`：一回合的操作次数上限，可配」：engine carries the value |
| 14 | `MemoryAndEstimateTest` | `test_append_new_msg_and_append_msg` | 覆盖「待并摘要 / 估算 / 统计 / 追加」：append new msg and append msg |
| 15 | `MemoryAndEstimateTest` | `test_pending_mem_flow` | 覆盖「待并摘要 / 估算 / 统计 / 追加」：pending mem flow |
| 16 | `MemoryAndEstimateTest` | `test_round_count` | 覆盖「待并摘要 / 估算 / 统计 / 追加」：round count |
| 17 | `MemoryAndEstimateTest` | `test_token_estimates` | 覆盖「待并摘要 / 估算 / 统计 / 追加」：token estimates |
| 18 | `RebuildTest` | `test_rebuild_from_messages` | 覆盖「时序重建（走 MVP 路径）」：rebuild from messages |

## test_context_plumbing.py

共 5 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ContextPlumbingTest` | `test_context_does_not_leak_outside_the_call` | 调用结束即还原：工具往返上下文不跨调用泄漏。 |
| 2 | `ContextPlumbingTest` | `test_live_state_reachable_from_tool_round` | 会话态（门控 / 实时状态 / 待确认）直接从会话上下文取。 |
| 3 | `ContextPlumbingTest` | `test_missing_contexts_degrade_instead_of_failing` | 没有 app/session（脚本直建引擎）时仍能跑，只是相关字段为空。 |
| 4 | `ContextPlumbingTest` | `test_service_lookup_from_tool_round` | 全局能力经上下文解析（不必在构造期注入）。 |
| 5 | `ContextPlumbingTest` | `test_tool_sees_all_three_contexts` | 覆盖「三级上下文在工具往返内可用」：tool sees all three contexts |

## test_context_source_slots.py

共 5 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ContextSourceSlotTest` | `test_duplicate_without_replace_rejected` | 覆盖「A class whose instances are single test cases」：duplicate without replace rejected |
| 2 | `ContextSourceSlotTest` | `test_replace_and_restore` | 覆盖「A class whose instances are single test cases」：replace and restore |
| 3 | `ContextSourceSlotTest` | `test_replace_context_assembly` | 覆盖「A class whose instances are single test cases」：replace context assembly |
| 4 | `ContextSourceSlotTest` | `test_replace_does_not_duplicate_backend_path` | 同路径 replace：注册表里只留一条，且内容是新的。 |
| 5 | `ContextSourceSlotTest` | `test_source_can_be_added_again_after_dispose` | 覆盖「A class whose instances are single test cases」：source can be added again after dispose |

## test_context_splice.py

共 6 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ContextSpliceTest` | `test_no_user_message_is_inserted_on_resume` | 恢复回合没有用户输入：绝不能凭空多一条 user 消息——那会让请求序列非法。 |
| 2 | `ContextSpliceTest` | `test_real_store_carries_the_splice` | ③ 用现有真实存储：确认那一刻写下结果事实就完成了拼接。 |
| 3 | `ContextSpliceTest` | `test_repeated_terminal_folds_to_one_tool_message` | 同一 `call_id` 的终态写两次时，派生对话里只有一条 tool 消息。 |
| 4 | `ContextSpliceTest` | `test_spliced_result_lands_exactly_after_the_tool_call` | ① 拼接后 `tool` 紧跟带 `tool_calls` 的 `assistant`——不插任何用户消息。 |
| 5 | `ContextSpliceTest` | `test_stale_empty_input_in_old_records_is_tolerated` | 第二道防线：会话记录里存着空的 `input_claimed` 时，派生仍必须给出合法序列。 |
| 6 | `ResumeSpliceNamingTest` | `test_written_fact_name_is_the_one_kernel_consumes` | 覆盖「`_splice_resume` 必须写内核当前认的结果事实名」：written fact name is the one kernel consumes |

## test_context_token_ratio.py

共 8 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `CalibrationContractTest` | `test_module_skips_context_without_the_protocol` | 覆盖「能力面走 `TokenCalibration` 协议，模块不再按方法名探测」：module skips context without the protocol |
| 2 | `CalibrationContractTest` | `test_pipeline_satisfies_the_protocol` | 覆盖「能力面走 `TokenCalibration` 协议，模块不再按方法名探测」：pipeline satisfies the protocol |
| 3 | `CalibrationContractTest` | `test_plain_object_is_not_calibratable` | 只实现装配的替身不算具备计量能力：模块据此跳过校正。 |
| 4 | `TokenRatioTest` | `test_default_ratio_is_identity` | 覆盖「上游比值 → 估算乘算」：default ratio is identity |
| 5 | `TokenRatioTest` | `test_invalid_usage_is_ignored` | 覆盖「上游比值 → 估算乘算」：invalid usage is ignored |
| 6 | `TokenRatioTest` | `test_observed_ratio_scales_every_consumer` | 分段与合计读同一份，乘算只发生一次。 |
| 7 | `TokenRatioTest` | `test_ratio_is_clamped` | 覆盖「上游比值 → 估算乘算」：ratio is clamped |
| 8 | `TokenRatioTest` | `test_ratio_uses_median_of_samples` | 单次抖动不该把预算带飞：四次样本里一次离群，中位数不受影响。 |

## test_conversation_queue.py

共 6 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ConversationQueueTest` | `test_claimed_cannot_be_recalled_or_cancelled` | 覆盖「A class whose instances are single test cases」：claimed cannot be recalled or cancelled |
| 2 | `ConversationQueueTest` | `test_draft_resubmit_preserves_agent_origin` | 覆盖「A class whose instances are single test cases」：draft resubmit preserves agent origin |
| 3 | `ConversationQueueTest` | `test_fifo_and_state` | 覆盖「A class whose instances are single test cases」：fifo and state |
| 4 | `ConversationQueueTest` | `test_image_roundtrip_and_recall` | 覆盖「A class whose instances are single test cases」：image roundtrip and recall |
| 5 | `ConversationQueueTest` | `test_persistence_and_claimed_recovery` | 覆盖「A class whose instances are single test cases」：persistence and claimed recovery |
| 6 | `ConversationQueueTest` | `test_system_item_hidden_but_claimable` | 覆盖「A class whose instances are single test cases」：system item hidden but claimable |

## test_core.py

共 58 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ArchitectureTest` | `test_abandoned_consumer_is_reported` | 消费者中途放弃迭代时，宿主给出 `abandoned` 而不是留一个 None 结论。 |
| 2 | `ArchitectureTest` | `test_data_never_rides_on_the_return_value` | 持久化事件与事实一一对应。 |
| 3 | `ArchitectureTest` | `test_events_stream_out_incrementally` | 流式：事件在产出那一刻就让出去，不是等回合跑完再一次性返回。 |
| 4 | `ArchitectureTest` | `test_every_module_returns_an_outcome_on_every_path` | 每个模块的每条路径都必须 return `Outcome`。 |
| 5 | `ArchitectureTest` | `test_halt_stops_the_chain_immediately` | 覆盖「内核自身的架构约束（判据在真实模块上重验）」：halt stops the chain immediately |
| 6 | `ArchitectureTest` | `test_host_knows_nothing_about_module_semantics` | 宿主只遍历与读四态：一条完全陌生的链也照跑。 |
| 7 | `ArchitectureTest` | `test_ports_expose_no_writable_public_fields` | 覆盖「内核自身的架构约束（判据在真实模块上重验）」：ports expose no writable public fields |
| 8 | `ArchitectureTest` | `test_runaway_chain_hits_the_guard` | 永远要求续行的模块撞护栏而不是死循环（那是模块 bug，不该拖死宿主）。 |
| 9 | `ArchitectureTest` | `test_swap_a_module_without_touching_others` | 换掉模型模块的实现，其余模块与宿主零改动。 |
| 10 | `ArchitectureTest` | `test_unknown_module_return_is_a_loud_error` | 覆盖「内核自身的架构约束（判据在真实模块上重验）」：unknown module return is a loud error |
| 11 | `BasicTurnTest` | `test_failed_tool_result_reaches_the_model_as_error` | 工具失败与成功同形：`{"ok":false,"error":…}`（来自结果事实）。 |
| 12 | `BasicTurnTest` | `test_failed_tool_with_data_keeps_envelope` | 失败附带 data 时仍是顶层 ok/error/data。 |
| 13 | `BasicTurnTest` | `test_message_sequence_is_valid_for_the_model` | 覆盖「纯文本回合：输入 → 模型 → 收尾」：message sequence is valid for the model |
| 14 | `BasicTurnTest` | `test_model_sees_the_real_tool_result_not_null` | 模型必须看到工具的真实结果——不能是 `null`。 |
| 15 | `BasicTurnTest` | `test_no_input_means_no_user_message` | 无新输入时不发 `input_claimed`（恢复回合的前提）。 |
| 16 | `BasicTurnTest` | `test_simple_answer_completes_in_one_pass` | 覆盖「纯文本回合：输入 → 模型 → 收尾」：simple answer completes in one pass |
| 17 | `BasicTurnTest` | `test_usage_is_emitted_when_provided` | 覆盖「纯文本回合：输入 → 模型 → 收尾」：usage is emitted when provided |
| 18 | `CancelTest` | `test_cancel_check_error_propagates` | 停止检查自己出错必须把异常抛出去，不得装成「未取消」。 |
| 19 | `CancelTest` | `test_canceled_batch_keeps_the_model_history_valid` | 补占位的根本理由：`assistant(tool_calls)` 必须配齐 tool 响应，否则下一回合请求被 API 拒。 |
| 20 | `CancelTest` | `test_no_cancel_check_means_no_stop` | 不传停止检查（脚本直建）时行为不变。 |
| 21 | `CancelTest` | `test_stop_before_any_tool_marks_all_as_canceled` | 入口检查点就被叫停：连模型都不叫，工具一个都不启动。 |
| 22 | `CancelTest` | `test_stop_is_recorded_as_stopped_not_paused` | `stopped` ≠ `paused` ≠ `halted`：三者语义不同，观察面靠它分辨。 |
| 23 | `CancelTest` | `test_stop_mid_batch_pads_the_remaining` | 跑到第 2 个调用前被叫停：第 1 个已完成，剩余全部补终态。 |
| 24 | `ContextSegmentsEventTest` | `test_dialogue_segment_grows_with_the_turn` | 对话段按真实内容估：把输入加大，近期记忆段必须变大。 |
| 25 | `ContextSegmentsEventTest` | `test_event_is_emitted_once_per_model_call` | 覆盖「分段快照事件：每次装配完请求发一条，载荷与真实请求一致」：event is emitted once per model call |
| 26 | `ContextSegmentsEventTest` | `test_every_segment_has_label_and_pct` | 覆盖「分段快照事件：每次装配完请求发一条，载荷与真实请求一致」：every segment has label and pct |
| 27 | `ContextSegmentsEventTest` | `test_last_segment_is_remaining` | 覆盖「分段快照事件：每次装配完请求发一条，载荷与真实请求一致」：last segment is remaining |
| 28 | `ContextSegmentsEventTest` | `test_payload_has_segments_and_total` | 覆盖「分段快照事件：每次装配完请求发一条，载荷与真实请求一致」：payload has segments and total |
| 29 | `ContextSegmentsEventTest` | `test_tool_round_emits_a_fresh_snapshot` | 工具往返会再装配一次 → 再发一条快照（分段随之变化）。 |
| 30 | `ContextSegmentsEventTest` | `test_total_is_the_sum_of_segments_without_remaining` | 覆盖「分段快照事件：每次装配完请求发一条，载荷与真实请求一致」：total is the sum of segments without remaining |
| 31 | `DedupOnFailureTest` | `test_failure_then_success_keeps_each_fact_once` | 真实装配路径：连续失败 K=1..3 → 每个事实仍只落一行。 |
| 32 | `DedupOnFailureTest` | `test_pending_queue_deduplicates_by_seq` | `_put_pending` 收到"已经排队过"的事件时不重复入队。 |
| 33 | `DedupOnFailureTest` | `test_retry_after_failure_never_duplicates_rows` | 同一事件 重复投递多次 → 磁盘上仍只有一份。 |
| 34 | `DurableRetryTest` | `test_failed_flush_survives_new_engine_each_turn` | 连续两次落盘失败 + 每回合新引擎 → 三回合的发言都要在磁盘上。 |
| 35 | `DurableRetryTest` | `test_no_failure_path_stays_clean` | 不失败时行为不变（防止"为了重试"污染正常路径）。 |
| 36 | `DurableRetryTest` | `test_retry_does_not_duplicate_rows_or_coordinates` | 重试不能造副本：`turn_started` 次数 = 回合数，坐标无重复。 |
| 37 | `InfrastructureTest` | `test_events_carry_a_storage_coordinate` | 事实必须带全局存储坐标 `_seq` —— 否则浏览器收不到 `id:`。 |
| 38 | `InfrastructureTest` | `test_facts_are_flushed_incrementally_not_only_at_turn_end` | 事实按趟增量落盘：不能攒到回合末尾（那会丢掉整回合）。 |
| 39 | `InfrastructureTest` | `test_ports_log_is_readonly` | `ports.log` 必须是只读视图 —— 否则模块能绕过 `emit` 写秘密事实。 |
| 40 | `InfrastructureTest` | `test_seq_does_not_stick_after_a_replay` | 适配层的存储坐标每事件独立 —— 回放一次不能让之后所有帧粘住旧坐标。 |
| 41 | `InfrastructureTest` | `test_suspend_emits_exactly_one_tool_end` | 挂起时同一 `tool_call_id` 只能有一帧 `tool_end`。 |
| 42 | `PortConflictTest` | `test_second_bind_on_same_port_raises` | 覆盖「端口被占时 `create_server` 必须抛错」：second bind on same port raises |
| 43 | `SessionLogViewIsolationTest` | `test_events_are_deep_copies` | 覆盖「只读视图不得让调用方穿过元素改到事实源」：events are deep copies |
| 44 | `StoreIntegrationTest` | `test_facts_persist_and_reload` | 覆盖「写入的事实能落进现有 `SessionStore`，且重启后能重建」：facts persist and reload |
| 45 | `SuspendBatchTest` | `test_placeholder_says_why_not_just_null` | 占位内容要说明原因，不能是空串或 `null`。 |
| 46 | `SuspendBatchTest` | `test_request_sequence_stays_valid_when_user_talks_instead_of_answering` | 挂起后用户不答确认、直接发新消息 → 请求序列仍必须合法。 |
| 47 | `SuspendBatchTest` | `test_suspend_mid_batch_gives_the_rest_a_terminal_fact` | 一条消息要求 [ask_user(c1), echo(c2)]，c1 挂起时 c2 必须有终态事实。 |
| 48 | `SuspendResumeTest` | `test_real_user_confirm_records_pending_confirm` | 覆盖「工具需要外部输入 → 挂起（终态）；用户作答 → 拼接结果 → 新回合」：real user confirm records pending confirm |
| 49 | `SuspendResumeTest` | `test_resume_needs_no_memory_state` | 恢复不依赖任何内存游标：丢掉宿主与模块，仅凭事实重建即可。 |
| 50 | `SuspendResumeTest` | `test_resume_splices_result_and_model_continues` | 覆盖「工具需要外部输入 → 挂起（终态）；用户作答 → 拼接结果 → 新回合」：resume splices result and model continues |
| 51 | `SuspendResumeTest` | `test_second_splice_would_duplicate_so_delivery_is_once` | 拼接没有幂等性：同一 `call_id` 交两次即非法。宿主须写前查重。 |
| 52 | `SuspendResumeTest` | `test_suspend_is_terminal_and_writes_no_tool_result` | 覆盖「工具需要外部输入 → 挂起（终态）；用户作答 → 拼接结果 → 新回合」：suspend is terminal and writes no tool result |
| 53 | `SuspendResumeTest` | `test_suspended_call_is_not_retried_within_the_turn` | 覆盖「工具需要外部输入 → 挂起（终态）；用户作答 → 拼接结果 → 新回合」：suspended call is not retried within the turn |
| 54 | `ToolLoopTest` | `test_tool_call_then_model_continues` | 覆盖「工具调用驱动多趟：续行由事实末端表达，不需要谁发续行信号」：tool call then model continues |
| 55 | `ToolLoopTest` | `test_tool_is_not_executed_twice` | 覆盖「工具调用驱动多趟：续行由事实末端表达，不需要谁发续行信号」：tool is not executed twice |
| 56 | `ToolLoopTest` | `test_two_round_trips` | 覆盖「工具调用驱动多趟：续行由事实末端表达，不需要谁发续行信号」：two round trips |
| 57 | `WiringTest` | `test_factory_receives_every_dependency_it_is_given` | `build_engine` 收到的依赖必须真的传进引擎（防"收了不用"）。 |
| 58 | `WiringTest` | `test_live_events_carry_a_storage_coordinate_through_app_session` | 经 `App.session` 跑一个回合，总线上的持久化事件必须带 `_seq`。 |

## test_coverage_edges.py

共 31 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `AppFacadeEdgeTest` | `test_app_init_and_loop_config` | 覆盖「A class whose instances are single test cases」：app init and loop config |
| 2 | `CommandSafetyEdgeTest` | `test_blacklist_and_safe_validation` | 覆盖「A class whose instances are single test cases」：blacklist and safe validation |
| 3 | `CommandSafetyEdgeTest` | `test_shell_and_output` | 覆盖「A class whose instances are single test cases」：shell and output |
| 4 | `CommandSafetyMoreTest` | `test_wrapper_and_more_branches` | 覆盖「A class whose instances are single test cases」：wrapper and more branches |
| 5 | `ExecutorErrorLogTest` | `test_error_log_report_and_rotate` | 覆盖「A class whose instances are single test cases」：error log report and rotate |
| 6 | `ExecutorErrorLogTest` | `test_executor_registry_without_slots` | 覆盖「A class whose instances are single test cases」：executor registry without slots |
| 7 | `ImageEmbedEdgeTest` | `test_budget_skip_is_reported` | 覆盖「A class whose instances are single test cases」：budget skip is reported |
| 8 | `ImageEmbedEdgeTest` | `test_invalid_attachments_are_ignored` | 覆盖「A class whose instances are single test cases」：invalid attachments are ignored |
| 9 | `ImageEmbedEdgeTest` | `test_placeholder_with_attachment_id` | 覆盖「A class whose instances are single test cases」：placeholder with attachment id |
| 10 | `ImageEmbedEdgeTest` | `test_png_dimensions` | 覆盖「A class whose instances are single test cases」：png dimensions |
| 11 | `ImageEmbedEdgeTest` | `test_shrink_zero_side_is_identity` | 覆盖「A class whose instances are single test cases」：shrink zero side is identity |
| 12 | `ImageEmbedEdgeTest` | `test_strip_old_images_and_attachment_meta` | 覆盖「A class whose instances are single test cases」：strip old images and attachment meta |
| 13 | `ImageEmbedEdgeTest` | `test_unknown_bytes_are_not_images` | 覆盖「A class whose instances are single test cases」：unknown bytes are not images |
| 14 | `LiveStateEdgeTest` | `test_command_input_targets` | 覆盖「A class whose instances are single test cases」：command input targets |
| 15 | `LiveStateEdgeTest` | `test_goal_effort_model_persist` | 覆盖「A class whose instances are single test cases」：goal effort model persist |
| 16 | `LiveStateEdgeTest` | `test_goal_mutation_and_trigger` | 覆盖「A class whose instances are single test cases」：goal mutation and trigger |
| 17 | `LiveStateEdgeTest` | `test_invalid_mode_rejected` | 覆盖「A class whose instances are single test cases」：invalid mode rejected |
| 18 | `LiveStateEdgeTest` | `test_mode_todo_and_autonomy` | 覆盖「A class whose instances are single test cases」：mode todo and autonomy |
| 19 | `SessionContextEdgeTest` | `test_approval_and_registry` | 覆盖「A class whose instances are single test cases」：approval and registry |
| 20 | `SessionLogEdgeTest` | `test_session_log_append_and_derive` | 覆盖「A class whose instances are single test cases」：session log append and derive |
| 21 | `SessionLogEdgeTest` | `test_tool_envelope_errors_and_elapsed` | 覆盖「A class whose instances are single test cases」：tool envelope errors and elapsed |
| 22 | `SessionLogEdgeTest` | `test_user_content_invalid_and_budget` | 覆盖「A class whose instances are single test cases」：user content invalid and budget |
| 23 | `SessionPathsEdgeTest` | `test_layout_creates_directories` | 覆盖「A class whose instances are single test cases」：layout creates directories |
| 24 | `SessionPathsEdgeTest` | `test_layout_preserves_existing_files` | 覆盖「A class whose instances are single test cases」：layout preserves existing files |
| 25 | `SubagentLifecycleEdgeTest` | `test_validate_guards` | 覆盖「A class whose instances are single test cases」：validate guards |
| 26 | `SubagentSeedEdgeTest` | `test_completed_turn_prefix` | 覆盖「A class whose instances are single test cases」：completed turn prefix |
| 27 | `SubagentSeedEdgeTest` | `test_seed_child_fresh` | 覆盖「A class whose instances are single test cases」：seed child fresh |
| 28 | `TitleEdgeTest` | `test_clean_title_strips_wrapping_and_clips` | 覆盖「A class whose instances are single test cases」：clean title strips wrapping and clips |
| 29 | `TitleEdgeTest` | `test_placeholder_title` | 覆盖「A class whose instances are single test cases」：placeholder title |
| 30 | `TitleEdgeTest` | `test_provider_generator_and_failure` | 覆盖「A class whose instances are single test cases」：provider generator and failure |
| 31 | `TitleEdgeTest` | `test_title_store_round_trip_and_invalid_id` | 覆盖「A class whose instances are single test cases」：title store round trip and invalid id |

## test_coverage_gaps.py

共 10 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `HostEventHelperTest` | `test_cancel_and_max_pass_events` | 覆盖「A class whose instances are single test cases」：cancel and max pass events |
| 2 | `HostEventHelperTest` | `test_terminal_event_covers_all_three_states` | 覆盖「A class whose instances are single test cases」：terminal event covers all three states |
| 3 | `ImageHelperTest` | `test_positions_select_and_strip` | 覆盖「A class whose instances are single test cases」：positions select and strip |
| 4 | `ImageHelperTest` | `test_strip_old_images_negative_limits` | 覆盖「A class whose instances are single test cases」：strip old images negative limits |
| 5 | `ModelHelperTest` | `test_build_request_without_context` | 覆盖「A class whose instances are single test cases」：build request without context |
| 6 | `ModelHelperTest` | `test_stream_cancel_returns_stopped` | 覆盖「A class whose instances are single test cases」：stream cancel returns stopped |
| 7 | `ModelHelperTest` | `test_stream_failure_returns_state` | 覆盖「A class whose instances are single test cases」：stream failure returns state |
| 8 | `ModelHelperTest` | `test_stream_parts_usage_and_tool_calls` | 覆盖「A class whose instances are single test cases」：stream parts usage and tool calls |
| 9 | `ToolHelperTest` | `test_cancel_rest_emits_pair_for_every_call` | 覆盖「A class whose instances are single test cases」：cancel rest emits pair for every call |
| 10 | `ToolHelperTest` | `test_result_events_cover_success_and_failure` | 覆盖「A class whose instances are single test cases」：result events cover success and failure |

## test_ctx_capabilities.py

共 8 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `CapabilitySurfaceTest` | `test_ctx_has_exactly_seven_capabilities` | 覆盖「能力面必须是可枚举的定值：有人塞第 8 项就该红」：ctx has exactly seven capabilities |
| 2 | `CapabilitySurfaceTest` | `test_missing_ctx_attribute_raises` | 缺字段必须当场抛 AttributeError，不许退化成 None 静默失效。 |
| 3 | `DataDirTest` | `test_data_dir_for_three_owner_kinds` | 覆盖「数据目录判据只有一条：owner 目录存在于 plugins/ 下」：data dir for three owner kinds |
| 4 | `PluginGetattrTest` | `test_no_getattr_on_plugin_ctx` | 覆盖「插件代码里不许对 ctx 做 getattr 兜底」：no getattr on plugin ctx |
| 5 | `PluginGetattrTest` | `test_whitelist_entries_still_exist` | 白名单必须还能对上真实代码，否则就是僵死豁免。 |
| 6 | `PluginMetaTest` | `test_bom_plugin_is_readable` | visual_operator 的 meta 带 UTF-8 BOM；直读 utf-8 会炸。 |
| 7 | `PluginMetaTest` | `test_plugin_meta_reads_all_real_plugins` | 覆盖「插件身份读法：编码与容错都要对真实插件成立」：plugin meta reads all real plugins |
| 8 | `RequiresGraphTest` | `test_requires_graph_is_acyclic` | 覆盖「依赖图必须无环，且每条依赖都排在用它的节点之前」：requires graph is acyclic |

## test_display_assets.py

共 3 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `DisplayAssetGateTest` | `test_invalid_host_javascript_fails_the_syntax_gate` | 覆盖「A class whose instances are single test cases」：invalid host javascript fails the syntax gate |
| 2 | `DisplayAssetGateTest` | `test_missing_or_empty_host_asset_is_rejected` | 覆盖「A class whose instances are single test cases」：missing or empty host asset is rejected |
| 3 | `DisplayAssetGateTest` | `test_vendor_bundle_matches_provenance_and_own_comments_remain_checked` | 覆盖「A class whose instances are single test cases」：vendor bundle matches provenance and own comments remain checked |

## test_display_extension.py

共 2 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `IndependentDisplayPluginTest` | `test_directory_only_extension_uses_declared_renderer_and_no_specific_plugin` | 覆盖「A class whose instances are single test cases」：directory only extension uses declared renderer and no specific plugin |
| 2 | `IndependentDisplayPluginTest` | `test_read_only_declaration_and_mode_failure_are_isolated` | 覆盖「A class whose instances are single test cases」：read only declaration and mode failure are isolated |

## test_edited_files.py

共 1 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `EditedFilesPageTest` | `test_list_is_assembled_on_the_live_stream_only` | 覆盖「A class whose instances are single test cases」：list is assembled on the live stream only |

## test_engineering_gates.py

共 4 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `EngineeringGatesTest` | `test_ci_timeout_is_a_failed_step` | 覆盖「A class whose instances are single test cases」：ci timeout is a failed step |
| 2 | `EngineeringGatesTest` | `test_coverage_configuration_includes_all_handwritten_domains` | 覆盖「A class whose instances are single test cases」：coverage configuration includes all handwritten domains |
| 3 | `EngineeringGatesTest` | `test_network_check_fails_for_failed_tests_without_outbound_requests` | 覆盖「A class whose instances are single test cases」：network check fails for failed tests without outbound requests |
| 4 | `EngineeringGatesTest` | `test_plugin_data_directory_is_found_without_runtime_files` | 覆盖「A class whose instances are single test cases」：plugin data directory is found without runtime files |

## test_entry_layer.py

共 19 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `BuildShellAppTest` | `test_default_data_root_is_used_when_omitted` | 覆盖「`build_shell_app`：默认交给多模型插件；显式 provider 原样使用」：default data root is used when omitted |
| 2 | `BuildShellAppTest` | `test_default_starts_without_model` | 覆盖「`build_shell_app`：默认交给多模型插件；显式 provider 原样使用」：default starts without model |
| 3 | `BuildShellAppTest` | `test_given_provider_and_store_are_used` | 覆盖「`build_shell_app`：默认交给多模型插件；显式 provider 原样使用」：given provider and store are used |
| 4 | `BuildShellAppTest` | `test_repository_config_has_no_model_section` | 覆盖「`build_shell_app`：默认交给多模型插件；显式 provider 原样使用」：repository config has no model section |
| 5 | `CliEntryTest` | `test_main_delegates_to_chat_main` | 覆盖「`agent.entry.cli`：配置检查在入口做，`chat.main` 只拿到 app 工…」：main delegates to chat main |
| 6 | `CliEntryTest` | `test_no_models_returns_none` | 覆盖「`agent.entry.cli`：配置检查在入口做，`chat.main` 只拿到 app 工…」：no models returns none |
| 7 | `HeadlessEntryTest` | `test_default_factory_wires_session_store` | 覆盖「`agent.entry.headless`：装配在入口，壳只负责跑一个回合并打印」：default factory wires session store |
| 8 | `HeadlessEntryTest` | `test_headless_prefers_runner_engine_over_app_run_turn` | 覆盖「`agent.entry.headless`：装配在入口，壳只负责跑一个回合并打印」：headless prefers runner engine over app run turn |
| 9 | `HeadlessEntryTest` | `test_main_defaults_to_smoke_text` | 覆盖「`agent.entry.headless`：装配在入口，壳只负责跑一个回合并打印」：main defaults to smoke text |
| 10 | `HeadlessEntryTest` | `test_main_fails_when_model_is_missing` | 覆盖「`agent.entry.headless`：装配在入口，壳只负责跑一个回合并打印」：main fails when model is missing |
| 11 | `HeadlessEntryTest` | `test_main_passes_first_argument_and_uses_factory` | 覆盖「`agent.entry.headless`：装配在入口，壳只负责跑一个回合并打印」：main passes first argument and uses factory |
| 12 | `HeadlessEntryTest` | `test_run_prints_one_line_per_event` | 覆盖「`agent.entry.headless`：装配在入口，壳只负责跑一个回合并打印」：run prints one line per event |
| 13 | `HeadlessEntryTest` | `test_run_session_maps_terminal_states` | 覆盖「`agent.entry.headless`：装配在入口，壳只负责跑一个回合并打印」：run session maps terminal states |
| 14 | `HeadlessEntryTest` | `test_run_session_returns_generated_cid` | 覆盖「`agent.entry.headless`：装配在入口，壳只负责跑一个回合并打印」：run session returns generated cid |
| 15 | `HeadlessEntryTest` | `test_run_session_timeout_cancels` | 覆盖「`agent.entry.headless`：装配在入口，壳只负责跑一个回合并打印」：run session timeout cancels |
| 16 | `WebMainTest` | `test_args_are_forwarded_to_shell_serve` | 覆盖「`agent.entry.web.main`：解析参数 → 装配 → 交给壳；真正的装配故障返回…」：args are forwarded to shell serve |
| 17 | `WebMainTest` | `test_empty_fs_root_passes_none` | 覆盖「`agent.entry.web.main`：解析参数 → 装配 → 交给壳；真正的装配故障返回…」：empty fs root passes none |
| 18 | `WebMainTest` | `test_open_flag_uses_main_page_without_model` | 覆盖「`agent.entry.web.main`：解析参数 → 装配 → 交给壳；真正的装配故障返回…」：open flag uses main page without model |
| 19 | `WebMainTest` | `test_unexpected_build_error_returns_2` | 覆盖「`agent.entry.web.main`：解析参数 → 装配 → 交给壳；真正的装配故障返回…」：unexpected build error returns 2 |

## test_environment_info.py

共 1 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `EnvironmentSectionTest` | `test_section_is_after_resource_and_before_coding` | 覆盖「A class whose instances are single test cases」：section is after resource and before coding |

## test_error_log.py

共 8 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `BuildAppErrorLogTest` | `test_build_app_registers_and_binds` | 覆盖「A class whose instances are single test cases」：build app registers and binds |
| 2 | `ErrorLogWriteTest` | `test_report_string_without_exc_type` | 覆盖「A class whose instances are single test cases」：report string without exc type |
| 3 | `ErrorLogWriteTest` | `test_report_writes_jsonl` | 覆盖「A class whose instances are single test cases」：report writes jsonl |
| 4 | `ErrorLogWriteTest` | `test_write_failure_does_not_raise` | 覆盖「A class whose instances are single test cases」：write failure does not raise |
| 5 | `ErrorReportFacadeTest` | `test_bound_sink_receives_call` | 覆盖「A class whose instances are single test cases」：bound sink receives call |
| 6 | `ErrorReportFacadeTest` | `test_sink_exception_does_not_raise` | 覆盖「A class whose instances are single test cases」：sink exception does not raise |
| 7 | `ToolPipelineErrorLogTest` | `test_await_user_not_reported` | 覆盖「A class whose instances are single test cases」：await user not reported |
| 8 | `ToolPipelineErrorLogTest` | `test_tool_exception_not_reported` | 覆盖「A class whose instances are single test cases」：tool exception not reported |

## test_event_bus.py

共 9 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `EngineEventSinkTest` | `test_sink_exception_does_not_break_turn` | 覆盖「引擎侧接线：回合事件流同步旁路发布」：sink exception does not break turn |
| 2 | `EngineEventSinkTest` | `test_turn_events_published_to_bus` | 覆盖「引擎侧接线：回合事件流同步旁路发布」：turn events published to bus |
| 3 | `EventBusTest` | `test_dispose_all` | 覆盖「总线本体：分发 / 过滤 / 隔离 / 生命周期」：dispose all |
| 4 | `EventBusTest` | `test_disposer_idempotent` | 覆盖「总线本体：分发 / 过滤 / 隔离 / 生命周期」：disposer idempotent |
| 5 | `EventBusTest` | `test_publish_dispatches_in_order` | 覆盖「总线本体：分发 / 过滤 / 隔离 / 生命周期」：publish dispatches in order |
| 6 | `EventBusTest` | `test_snapshot_iteration` | 覆盖「总线本体：分发 / 过滤 / 隔离 / 生命周期」：snapshot iteration |
| 7 | `EventBusTest` | `test_subscribe_validation` | 覆盖「总线本体：分发 / 过滤 / 隔离 / 生命周期」：subscribe validation |
| 8 | `EventBusTest` | `test_subscriber_exception_isolated` | 覆盖「总线本体：分发 / 过滤 / 隔离 / 生命周期」：subscriber exception isolated |
| 9 | `EventBusTest` | `test_type_filter` | 覆盖「总线本体：分发 / 过滤 / 隔离 / 生命周期」：type filter |

## test_executor_registry.py

共 4 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ExecutorSlotTest` | `test_add_with_replace_option` | 覆盖「A class whose instances are single test cases」：add with replace option |
| 2 | `ExecutorSlotTest` | `test_commit_write_prefers_replaced_executor` | 覆盖「A class whose instances are single test cases」：commit write prefers replaced executor |
| 3 | `ExecutorSlotTest` | `test_names_lists_replaced_executor_slots` | 覆盖「A class whose instances are single test cases」：names lists replaced executor slots |
| 4 | `ExecutorSlotTest` | `test_replace_and_restore` | 覆盖「A class whose instances are single test cases」：replace and restore |

## test_fact_compat.py

共 7 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ClassicToolResultTest` | `test_await_user_intermediate_result_does_not_reach_the_model` | 标了 `await_user` 的中间结果不交给模型（按定义还没返回）。 |
| 2 | `ClassicToolResultTest` | `test_cancel_without_a_closing_terminal_still_reaches_the_model` | 取消只写下 tool_failed、没有第二条终态时，模型仍要看到取消，而不是被请去重问。 |
| 3 | `ClassicToolResultTest` | `test_new_format_result_is_not_duplicated` | 新格式（`tool_done` + `tool_ended`）下不得因为认 `tool_result` 而多一条。 |
| 4 | `ClassicToolResultTest` | `test_user_answer_survives_in_the_tool_message` | 覆盖「历史记录里的 `tool_result` 结果事实必须仍被消费」：user answer survives in the tool message |
| 5 | `LegacyResultDoesNotReplayTest` | `test_intermediate_legacy_result_is_not_terminal` | 覆盖「旧日志的 `tool_result` 也必须算结果，不能被当成未执行再跑一遍」：intermediate legacy result is not terminal |
| 6 | `LegacyResultDoesNotReplayTest` | `test_legacy_result_at_tail_expects_model` | 覆盖「旧日志的 `tool_result` 也必须算结果，不能被当成未执行再跑一遍」：legacy result at tail expects model |
| 7 | `LegacyResultDoesNotReplayTest` | `test_legacy_result_closes_the_call` | 覆盖「旧日志的 `tool_result` 也必须算结果，不能被当成未执行再跑一遍」：legacy result closes the call |

## test_file_responses.py

共 4 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `FileResponsesTest` | `test_bounded_reads_disconnect_and_capacity_always_close` | 覆盖「A class whose instances are single test cases」：bounded reads disconnect and capacity always close |
| 2 | `FileResponsesTest` | `test_large_head_and_range_only_touch_requested_bytes` | 覆盖「A class whose instances are single test cases」：large head and range only touch requested bytes |
| 3 | `FileResponsesTest` | `test_real_handle_path_and_replacement_check` | 覆盖「A class whose instances are single test cases」：real handle path and replacement check |
| 4 | `FileResponsesTest` | `test_request_maps_are_copied_read_only_and_range_limits` | 覆盖「A class whose instances are single test cases」：request maps are copied read only and range limits |

## test_file_safety.py

共 24 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `LayoutTest` | `test_broken_metadata_only_affects_its_own_version` | 覆盖「结构：<root>/<路径哈希>/<版本目录>/{original,metadata.json…」：broken metadata only affects its own version |
| 2 | `LayoutTest` | `test_create_returns_none_for_missing_file` | 覆盖「结构：<root>/<路径哈希>/<版本目录>/{original,metadata.json…」：create returns none for missing file |
| 3 | `LayoutTest` | `test_directory_names_carry_no_filename` | 目录名一律是短码 + 时间戳 —— 不塞文件名，也就不出现一串 `_`。 |
| 4 | `LayoutTest` | `test_files_are_grouped_by_path_hash` | 同一文件的所有版本在同一个哈希目录下。 |
| 5 | `LayoutTest` | `test_list_for_is_newest_first` | 覆盖「结构：<root>/<路径哈希>/<版本目录>/{original,metadata.json…」：list for is newest first |
| 6 | `LayoutTest` | `test_long_diff_is_clipped_and_marked` | 超长 diff 截断后要标明截断了 —— 静默截断会被读成"改动就这么点"。 |
| 7 | `LayoutTest` | `test_read_returns_the_bytes_that_were_backed_up` | 覆盖「结构：<root>/<路径哈希>/<版本目录>/{original,metadata.json…」：read returns the bytes that were backed up |
| 8 | `LayoutTest` | `test_same_second_versions_keep_chronological_order` | 同一秒内的多次改动必须能排出先后 —— 时间戳要精确到毫秒。 |
| 9 | `LayoutTest` | `test_two_different_files_never_share_a_group` | 中文名不同的两个文件必须各自一组（净化方案下会互相分不开）。 |
| 10 | `LayoutTest` | `test_unknown_mod_id_is_none` | 覆盖「结构：<root>/<路径哈希>/<版本目录>/{original,metadata.json…」：unknown mod id is none |
| 11 | `LayoutTest` | `test_versions_are_self_describing` | 覆盖「结构：<root>/<路径哈希>/<版本目录>/{original,metadata.json…」：versions are self describing |
| 12 | `PathHashTest` | `test_different_paths_differ` | 覆盖「A class whose instances are single test cases」：different paths differ |
| 13 | `PathHashTest` | `test_hash_is_short_hex` | 覆盖「A class whose instances are single test cases」：hash is short hex |
| 14 | `PathHashTest` | `test_same_path_same_hash` | 覆盖「A class whose instances are single test cases」：same path same hash |
| 15 | `PruneTest` | `test_prune_ignores_stray_files_at_the_root` | 覆盖「按版本目录名里的日期段清理；某文件的版本清空后收掉它的哈希目录」：prune ignores stray files at the root |
| 16 | `PruneTest` | `test_prune_keeps_the_group_while_any_version_survives` | 覆盖「按版本目录名里的日期段清理；某文件的版本清空后收掉它的哈希目录」：prune keeps the group while any version survives |
| 17 | `PruneTest` | `test_prune_leaves_unparseable_version_names` | 版本名不含合法日期时不动 —— 可能是人工放进来的。 |
| 18 | `PruneTest` | `test_prune_on_missing_root_is_noop` | 覆盖「按版本目录名里的日期段清理；某文件的版本清空后收掉它的哈希目录」：prune on missing root is noop |
| 19 | `PruneTest` | `test_prune_removes_older_than_retention` | 覆盖「按版本目录名里的日期段清理；某文件的版本清空后收掉它的哈希目录」：prune removes older than retention |
| 20 | `PruneTest` | `test_prune_removes_the_group_once_all_versions_are_gone` | 覆盖「按版本目录名里的日期段清理；某文件的版本清空后收掉它的哈希目录」：prune removes the group once all versions are gone |
| 21 | `RecycleTest` | `test_move_puts_the_file_under_a_day_directory` | 覆盖「A class whose instances are single test cases」：move puts the file under a day directory |
| 22 | `RecycleTest` | `test_target_for_sanitizes_the_name` | 覆盖「A class whose instances are single test cases」：target for sanitizes the name |
| 23 | `VersionTimeTextTest` | `test_returns_empty_when_format_does_not_match` | 覆盖「A class whose instances are single test cases」：returns empty when format does not match |
| 24 | `VersionTimeTextTest` | `test_reverse_parses_the_timestamp` | 覆盖「A class whose instances are single test cases」：reverse parses the timestamp |

## test_file_size_format.py

共 4 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `FileSizeFormatTest` | `test_bad_values_are_empty` | 覆盖「A class whose instances are single test cases」：bad values are empty |
| 2 | `FileSizeFormatTest` | `test_never_uses_byte_unit` | 任何大小都不出现"字节"。 |
| 3 | `FileSizeFormatTest` | `test_rounds_before_choosing_the_unit` | 先舍入再定单位 —— 否则 1048575 会显示成 `1024 KB`。 |
| 4 | `FileSizeFormatTest` | `test_sub_kilobyte_becomes_decimal_kb` | 覆盖「A class whose instances are single test cases」：sub kilobyte becomes decimal kb |

## test_four_step_gate.py

共 10 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ChangePayloadTest` | `test_new_file_flag_for_empty_old` | 旧内容为空表示新文件；这一判定不依赖被删掉的字段。 |
| 2 | `ChangePayloadTest` | `test_payload_has_only_diff_not_full_text` | 字段集合固定：有 diff 与统计，没有 old_text/new_text。 |
| 3 | `FourStepGateTest` | `test_happy_path_four_steps` | 四步全流程：预览 → 确认 → 提交（真实写入）→ 重读。 |
| 4 | `FourStepGateTest` | `test_no_preview_denied` | 无预览的直接提交被拒。 |
| 5 | `FourStepGateTest` | `test_pending_cap_evicts_oldest` | 未提交预览满额时，新登记挤掉最旧的一条。 |
| 6 | `FourStepGateTest` | `test_relative_suffix_does_not_bypass_pending_review` | 相对路径的同名后缀不是同一文件；不能借此绕过写后 review。 |
| 7 | `FourStepGateTest` | `test_reread_required_for_next_edit` | 写后未重读前，再次提交被拒；read 后放行。 |
| 8 | `FourStepGateTest` | `test_same_path_keeps_only_latest_preview` | 同一写目标再次预览时，旧 confirm_id 被挤掉。 |
| 9 | `FourStepGateTest` | `test_snapshot_binding_and_single_use` | 提交内容以快照为准；confirm_id 一次性。 |
| 10 | `FourStepGateTest` | `test_unconfirmed_preview_denied` | 协议顺序：预览后未确认即提交，被拒。 |

## test_frame_shape_align.py

共 6 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `HistoryContractTest` | `test_items_carry_tool_role_for_cards` | 工具卡靠 `items` 里的 `tool` 角色重建（气泡之外还有卡片要恢复）。 |
| 2 | `HistoryContractTest` | `test_no_events_field` | 逐条老事件不再随回显下发 —— 浏览器不读它，而它按事件条数增长。 |
| 3 | `HistoryContractTest` | `test_payload_carries_only_what_the_page_reads` | 只给回显需要的三样：`ok` / `items` / `context_layout` / `todo_list`。 |
| 4 | `SseFrameContractTest` | `test_every_frame_carries_cid` | 覆盖「SSE 帧的契约」：every frame carries cid |
| 5 | `SseFrameContractTest` | `test_frames_are_single_line_json` | 一帧一行 JSON（SSE 的 `data:` 行按行发，不能含裸换行）。 |
| 6 | `SseFrameContractTest` | `test_seq_never_leaks_into_frame_payloads` | 内核坐标只用于 SSE 的 `id:` 行，不能留在帧载荷里。 |

## test_frozen_data_root.py

共 3 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `FrozenDataRootTest` | `test_env_override_wins_over_frozen` | 覆盖「A class whose instances are single test cases」：env override wins over frozen |
| 2 | `FrozenDataRootTest` | `test_frozen_uses_user_data_root` | 覆盖「A class whose instances are single test cases」：frozen uses user data root |
| 3 | `FrozenDataRootTest` | `test_windows_user_data_root` | 覆盖「A class whose instances are single test cases」：windows user data root |

## test_gate_negative.py

共 74 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `AcceptanceSkipGateTest` | `test_duplicates_do_not_count_twice` | 覆盖「验收 skip：预算上限与白名单都必须能触发」：duplicates do not count twice |
| 2 | `AcceptanceSkipGateTest` | `test_non_whitelisted_fails` | 覆盖「验收 skip：预算上限与白名单都必须能触发」：non whitelisted fails |
| 3 | `AcceptanceSkipGateTest` | `test_over_budget_fails` | 覆盖「验收 skip：预算上限与白名单都必须能触发」：over budget fails |
| 4 | `AcceptanceSkipGateTest` | `test_whitelisted_within_budget_passes` | 覆盖「验收 skip：预算上限与白名单都必须能触发」：whitelisted within budget passes |
| 5 | `ApplicabilityGateTest` | `test_counts_and_ratio_visible` | 覆盖「例外申报表：列数、准则编号、原因长度、未知准则、缺表」：counts and ratio visible |
| 6 | `ApplicabilityGateTest` | `test_english_header_and_value_pass` | 覆盖「例外申报表：列数、准则编号、原因长度、未知准则、缺表」：english header and value pass |
| 7 | `ApplicabilityGateTest` | `test_missing_table_fails` | 覆盖「例外申报表：列数、准则编号、原因长度、未知准则、缺表」：missing table fails |
| 8 | `ApplicabilityGateTest` | `test_rule_ids_are_wellformed` | 编号格式错会让整张表无法申报；分节标题混进来会稀释占比。 |
| 9 | `ApplicabilityGateTest` | `test_short_reason_fails` | 覆盖「例外申报表：列数、准则编号、原因长度、未知准则、缺表」：short reason fails |
| 10 | `ApplicabilityGateTest` | `test_stale_id_fails_through_main` | 端到端：拿真实编号集合比对一条不存在的编号，门禁必须退出 1。 |
| 11 | `ApplicabilityGateTest` | `test_unknown_rule_id_fails` | 覆盖「例外申报表：列数、准则编号、原因长度、未知准则、缺表」：unknown rule id fails |
| 12 | `ApplicabilityGateTest` | `test_well_formed_row_passes` | 覆盖「例外申报表：列数、准则编号、原因长度、未知准则、缺表」：well formed row passes |
| 13 | `ArchitectureHygieneGateTest` | `test_cross_layer_private_import_fails` | 覆盖「跨层私有导入 / 内核插件名 / quality_gate 回流」：cross layer private import fails |
| 14 | `ArchitectureHygieneGateTest` | `test_plugin_name_in_core_fails` | 覆盖「跨层私有导入 / 内核插件名 / quality_gate 回流」：plugin name in core fails |
| 15 | `ArchitectureHygieneGateTest` | `test_quality_gate_real_module_passes` | 覆盖「跨层私有导入 / 内核插件名 / quality_gate 回流」：quality gate real module passes |
| 16 | `ArchitectureHygieneGateTest` | `test_quality_gate_shim_import_fails` | 覆盖「跨层私有导入 / 内核插件名 / quality_gate 回流」：quality gate shim import fails |
| 17 | `ArchitectureHygieneGateTest` | `test_same_layer_private_import_passes` | 覆盖「跨层私有导入 / 内核插件名 / quality_gate 回流」：same layer private import passes |
| 18 | `CommentStyleGateTest` | `test_clean_comment_passes` | 覆盖「注释文案：只吃注释/文档串，代码里的同名词不误伤」：clean comment passes |
| 19 | `CommentStyleGateTest` | `test_code_unpacking_is_not_emphasis` | 覆盖「注释文案：只吃注释/文档串，代码里的同名词不误伤」：code unpacking is not emphasis |
| 20 | `CommentStyleGateTest` | `test_command_to_reader_fails` | 覆盖「注释文案：只吃注释/文档串，代码里的同名词不误伤」：command to reader fails |
| 21 | `CommentStyleGateTest` | `test_markdown_emphasis_across_lines_fails` | 覆盖「注释文案：只吃注释/文档串，代码里的同名词不误伤」：markdown emphasis across lines fails |
| 22 | `CommentStyleGateTest` | `test_markdown_emphasis_comment_fails` | 覆盖「注释文案：只吃注释/文档串，代码里的同名词不误伤」：markdown emphasis comment fails |
| 23 | `CommentStyleGateTest` | `test_string_literal_is_not_comment` | 覆盖「注释文案：只吃注释/文档串，代码里的同名词不误伤」：string literal is not comment |
| 24 | `CommentStyleGateTest` | `test_todo_comment_fails` | 覆盖「注释文案：只吃注释/文档串，代码里的同名词不误伤」：todo comment fails |
| 25 | `ComplexityGateTest` | `test_big_file_fails_without_registry` | 覆盖「复杂度：任何超阈值文件/函数都必须失败，没有豁免表」：big file fails without registry |
| 26 | `ComplexityGateTest` | `test_generated_doc_drift_is_reported` | 覆盖「复杂度：任何超阈值文件/函数都必须失败，没有豁免表」：generated doc drift is reported |
| 27 | `ConfigDriftGateTest` | `test_model_plugin_rejects_unknown_key` | 覆盖「配置漂移：真实文件只允许使用 schema 登记的键」：model plugin rejects unknown key |
| 28 | `ConfigDriftGateTest` | `test_real_file_extra_key_reports_line_number` | 覆盖「配置漂移：真实文件只允许使用 schema 登记的键」：real file extra key reports line number |
| 29 | `ConfigDriftGateTest` | `test_real_file_subset_passes` | 覆盖「配置漂移：真实文件只允许使用 schema 登记的键」：real file subset passes |
| 30 | `ConfigDriftGateTest` | `test_unknown_section_fails` | 覆盖「配置漂移：真实文件只允许使用 schema 登记的键」：unknown section fails |
| 31 | `ConfigModelExampleGateTest` | `test_compare_model_example_detects_changed_section` | 覆盖「A class whose instances are single test cases」：compare model example detects changed section |
| 32 | `ConfigModelExampleGateTest` | `test_compare_model_example_detects_extra_key` | 覆盖「A class whose instances are single test cases」：compare model example detects extra key |
| 33 | `ConfigModelExampleGateTest` | `test_compare_model_example_positive` | 覆盖「A class whose instances are single test cases」：compare model example positive |
| 34 | `ConfigModelExampleGateTest` | `test_compare_model_example_requires_keys` | 覆盖「A class whose instances are single test cases」：compare model example requires keys |
| 35 | `ConfirmWordingGateTest` | `test_compliant_wording_passes` | 覆盖「写盘指引：缺解锁工具、含糊写法、解释性内容都必须失败」：compliant wording passes |
| 36 | `ConfirmWordingGateTest` | `test_explanatory_wording_fails` | 覆盖「写盘指引：缺解锁工具、含糊写法、解释性内容都必须失败」：explanatory wording fails |
| 37 | `ConfirmWordingGateTest` | `test_gate_without_next_step_fails` | 覆盖「写盘指引：缺解锁工具、含糊写法、解释性内容都必须失败」：gate without next step fails |
| 38 | `ConfirmWordingGateTest` | `test_missing_unlock_tool_fails` | 覆盖「写盘指引：缺解锁工具、含糊写法、解释性内容都必须失败」：missing unlock tool fails |
| 39 | `ConfirmWordingGateTest` | `test_vague_wording_fails` | 覆盖「写盘指引：缺解锁工具、含糊写法、解释性内容都必须失败」：vague wording fails |
| 40 | `CoverageGateTest` | `test_at_or_above_floor_passes` | 覆盖「覆盖率：低于下限、缺数据都要失败」：at or above floor passes |
| 41 | `CoverageGateTest` | `test_below_floor_fails` | 覆盖「覆盖率：低于下限、缺数据都要失败」：below floor fails |
| 42 | `CoverageGateTest` | `test_missing_group_fails` | 覆盖「覆盖率：低于下限、缺数据都要失败」：missing group fails |
| 43 | `DataCleanlinessGateTest` | `test_unknown_data_path_is_neither_runtime_nor_user_data` | 覆盖「A class whose instances are single test cases」：unknown data path is neither runtime nor user data |
| 44 | `DataCleanlinessGateTest` | `test_user_review_artifacts_are_not_test_pollution` | 覆盖「A class whose instances are single test cases」：user review artifacts are not test pollution |
| 45 | `DataCleanlinessGateTest` | `test_windows_runtime_paths_are_normalized` | 覆盖「A class whose instances are single test cases」：windows runtime paths are normalized |
| 46 | `GeneratedArtifactDriftTest` | `test_ci_workflow_byte_drift_fails` | 覆盖「生成物门禁：直接改动 CI / 单测清单必须被 --check 抓到」：ci workflow byte drift fails |
| 47 | `GeneratedArtifactDriftTest` | `test_ci_workflow_current_is_clean` | 覆盖「生成物门禁：直接改动 CI / 单测清单必须被 --check 抓到」：ci workflow current is clean |
| 48 | `GeneratedArtifactDriftTest` | `test_render_contains_every_gate_and_acceptance` | 覆盖「生成物门禁：直接改动 CI / 单测清单必须被 --check 抓到」：render contains every gate and acceptance |
| 49 | `GeneratedArtifactDriftTest` | `test_unit_tests_md_drift_fails` | 覆盖「生成物门禁：直接改动 CI / 单测清单必须被 --check 抓到」：unit tests md drift fails |
| 50 | `GeneratedComplexityDocGateTest` | `test_check_accepts_generated_text` | 覆盖「A class whose instances are single test cases」：check accepts generated text |
| 51 | `GeneratedComplexityDocGateTest` | `test_check_detects_drift` | 覆盖「A class whose instances are single test cases」：check detects drift |
| 52 | `GeneratedComplexityDocGateTest` | `test_check_detects_extra_content` | 覆盖「A class whose instances are single test cases」：check detects extra content |
| 53 | `GeneratedComplexityDocGateTest` | `test_check_detects_missing_file` | 覆盖「A class whose instances are single test cases」：check detects missing file |
| 54 | `ImportDirectionGateTest` | `test_boot_may_import_layers` | 覆盖「向上导入与反向依赖装配根都必须被抓到」：boot may import layers |
| 55 | `ImportDirectionGateTest` | `test_common_cannot_import_core` | 覆盖「向上导入与反向依赖装配根都必须被抓到」：common cannot import core |
| 56 | `ImportDirectionGateTest` | `test_composition_root_import_fails` | 覆盖「向上导入与反向依赖装配根都必须被抓到」：composition root import fails |
| 57 | `ImportDirectionGateTest` | `test_downward_import_passes` | 覆盖「向上导入与反向依赖装配根都必须被抓到」：downward import passes |
| 58 | `ImportDirectionGateTest` | `test_type_checking_annotation_is_allowed` | 覆盖「向上导入与反向依赖装配根都必须被抓到」：type checking annotation is allowed |
| 59 | `ImportDirectionGateTest` | `test_unknown_top_level_package_fails` | 覆盖「向上导入与反向依赖装配根都必须被抓到」：unknown top level package fails |
| 60 | `ImportDirectionGateTest` | `test_update_health_exception_is_narrow` | 覆盖「向上导入与反向依赖装配根都必须被抓到」：update health exception is narrow |
| 61 | `ImportDirectionGateTest` | `test_upward_import_fails` | 覆盖「向上导入与反向依赖装配根都必须被抓到」：upward import fails |
| 62 | `PythonFloorGateTest` | `test_ordinary_function_passes` | 覆盖「3.11 / 3.12 语法必须在 3.10 下限门禁里报出来」：ordinary function passes |
| 63 | `PythonFloorGateTest` | `test_pep695_generic_fails` | 覆盖「3.11 / 3.12 语法必须在 3.10 下限门禁里报出来」：pep695 generic fails |
| 64 | `ReadmeGateTest` | `test_acceptance_count_drift_fails` | 覆盖「README 事实：步数、门禁数、用例数写错或标记缺失都必须失败」：acceptance count drift fails |
| 65 | `ReadmeGateTest` | `test_consistent_readme_passes` | 覆盖「README 事实：步数、门禁数、用例数写错或标记缺失都必须失败」：consistent readme passes |
| 66 | `ReadmeGateTest` | `test_gate_count_drift_fails` | 覆盖「README 事实：步数、门禁数、用例数写错或标记缺失都必须失败」：gate count drift fails |
| 67 | `ReadmeGateTest` | `test_missing_marker_fails` | 覆盖「README 事实：步数、门禁数、用例数写错或标记缺失都必须失败」：missing marker fails |
| 68 | `ReadmeGateTest` | `test_step_count_drift_fails` | 覆盖「README 事实：步数、门禁数、用例数写错或标记缺失都必须失败」：step count drift fails |
| 69 | `ReadmeGateTest` | `test_test_count_drift_fails` | 覆盖「README 事实：步数、门禁数、用例数写错或标记缺失都必须失败」：test count drift fails |
| 70 | `ReadmeGateTest` | `test_unknown_data_dir_fails` | 覆盖「README 事实：步数、门禁数、用例数写错或标记缺失都必须失败」：unknown data dir fails |
| 71 | `UiJsGateTest` | `test_defined_helper_passes` | 覆盖「UI JS：调用未定义的辅助函数必须被抓到」：defined helper passes |
| 72 | `UiJsGateTest` | `test_model_id_literal_is_rejected` | 覆盖「UI JS：调用未定义的辅助函数必须被抓到」：model id literal is rejected |
| 73 | `UiJsGateTest` | `test_plain_words_are_not_model_ids` | 覆盖「UI JS：调用未定义的辅助函数必须被抓到」：plain words are not model ids |
| 74 | `UiJsGateTest` | `test_undefined_helper_call_fails` | 覆盖「UI JS：调用未定义的辅助函数必须被抓到」：undefined helper call fails |

## test_goal_runner.py

共 8 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `CancelTest` | `test_auto_rounds_are_capped` | 目标写歪时不能无限烧下去。 |
| 2 | `CancelTest` | `test_cancel_stops_goal_continuation` | 取消后必须停 —— 不判取消位就是死循环。 |
| 3 | `CancelTest` | `test_goal_rounds_counter_advances` | 界面要显示"已自动推进 N 回合"，计数必须真的在涨。 |
| 4 | `ContinuationTextTest` | `test_active_goal_wins_over_hardcoded_prompt` | 覆盖「`_next_continuation_text` 的判定表（不启线程，直接问）」：active goal wins over hardcoded prompt |
| 5 | `ContinuationTextTest` | `test_goal_absent_falls_back_to_autonomy_switch` | 覆盖「`_next_continuation_text` 的判定表（不启线程，直接问）」：goal absent falls back to autonomy switch |
| 6 | `ContinuationTextTest` | `test_paused_and_done_stop_even_when_autonomy_on` | 目标说了算：暂停/达成后不能再被自主开关顶回去。 |
| 7 | `GoalQueueFallbackTest` | `test_goal_turn_is_queued_when_run_slot_is_taken` | 覆盖「A class whose instances are single test cases」：goal turn is queued when run slot is taken |
| 8 | `StartFailureTest` | `test_start_failure_releases_placeholder` | 线程没起来时必须释放占位，否则会话永久显示在跑。 |

## test_gui_launcher.py

共 12 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `GuiLauncherTest` | `test_activate_window_uses_windows_api` | 覆盖「A class whose instances are single test cases」：activate window uses windows api |
| 2 | `GuiLauncherTest` | `test_activate_window_without_handle` | 覆盖「A class whose instances are single test cases」：activate window without handle |
| 3 | `GuiLauncherTest` | `test_drag_top_bridge_requires_window_and_uses_native_monitor_query` | 覆盖「A class whose instances are single test cases」：drag top bridge requires window and uses native monitor query |
| 4 | `GuiLauncherTest` | `test_failed_window_still_stops_child` | 覆盖「A class whose instances are single test cases」：failed window still stops child |
| 5 | `GuiLauncherTest` | `test_launch_owns_child_and_stops_it` | 覆盖「A class whose instances are single test cases」：launch owns child and stops it |
| 6 | `GuiLauncherTest` | `test_missing_entry_returns_nonzero` | 覆盖「A class whose instances are single test cases」：missing entry returns nonzero |
| 7 | `GuiLauncherTest` | `test_native_shown_callback_enables_taskbar_minimize` | 覆盖「A class whose instances are single test cases」：native shown callback enables taskbar minimize |
| 8 | `GuiLauncherTest` | `test_occupied_explicit_port_restarts_old_agent` | 覆盖「A class whose instances are single test cases」：occupied explicit port restarts old agent |
| 9 | `GuiLauncherTest` | `test_open_window_enables_text_selection` | 覆盖「A class whose instances are single test cases」：open window enables text selection |
| 10 | `GuiLauncherTest` | `test_pick_port_and_storage_path` | 覆盖「A class whose instances are single test cases」：pick port and storage path |
| 11 | `GuiLauncherTest` | `test_startup_helpers_do_not_create_windows_console` | 覆盖「A class whose instances are single test cases」：startup helpers do not create windows console |
| 12 | `GuiLauncherTest` | `test_window_close_stops_supervisor_and_destroys_window` | 覆盖「A class whose instances are single test cases」：window close stops supervisor and destroys window |

## test_history_page.py

共 17 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `FoldRoundsTest` | `test_chars_equal_sum_items` | 覆盖「A class whose instances are single test cases」：chars equal sum items |
| 2 | `FoldRoundsTest` | `test_empty` | 覆盖「A class whose instances are single test cases」：empty |
| 3 | `FoldRoundsTest` | `test_host_turn_keeps_multiple_inbox_inputs_and_tool_text_together` | 覆盖「A class whose instances are single test cases」：host turn keeps multiple inbox inputs and tool text together |
| 4 | `FoldRoundsTest` | `test_residual_events_before_first_input` | 覆盖「A class whose instances are single test cases」：residual events before first input |
| 5 | `FoldRoundsTest` | `test_round_anchor_and_order` | 覆盖「A class whose instances are single test cases」：round anchor and order |
| 6 | `FoldRoundsTest` | `test_tool_lifecycle_stays_in_round` | 覆盖「A class whose instances are single test cases」：tool lifecycle stays in round |
| 7 | `ItemCostTest` | `test_tool_uses_script_args_preview_and_images` | 覆盖「A class whose instances are single test cases」：tool uses script args preview and images |
| 8 | `ItemCostTest` | `test_user_and_attachments` | 覆盖「A class whose instances are single test cases」：user and attachments |
| 9 | `SelectPageTest` | `test_before_is_exclusive` | 覆盖「A class whose instances are single test cases」：before is exclusive |
| 10 | `SelectPageTest` | `test_before_older_than_everything_returns_empty` | 覆盖「A class whose instances are single test cases」：before older than everything returns empty |
| 11 | `SelectPageTest` | `test_budget_constant` | 覆盖「A class whose instances are single test cases」：budget constant |
| 12 | `SelectPageTest` | `test_budget_reaches_threshold_and_includes_whole_round` | 覆盖「A class whose instances are single test cases」：budget reaches threshold and includes whole round |
| 13 | `SelectPageTest` | `test_exact_before_does_not_return_that_round` | 覆盖「A class whose instances are single test cases」：exact before does not return that round |
| 14 | `SelectPageTest` | `test_full_traversal_has_no_missing_or_duplicate_rounds` | 覆盖「A class whose instances are single test cases」：full traversal has no missing or duplicate rounds |
| 15 | `SelectPageTest` | `test_next_before_only_when_has_more` | 覆盖「A class whose instances are single test cases」：next before only when has more |
| 16 | `SelectPageTest` | `test_page_values_are_copies` | 覆盖「A class whose instances are single test cases」：page values are copies |
| 17 | `SelectPageTest` | `test_single_round_over_budget_is_returned_whole` | 覆盖「A class whose instances are single test cases」：single round over budget is returned whole |

## test_host_service_slots.py

共 2 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `HostServiceSlotTest` | `test_dispose_removes_default_slot` | 覆盖「A class whose instances are single test cases」：dispose removes default slot |
| 2 | `HostServiceSlotTest` | `test_replace_service_and_restore` | 覆盖「A class whose instances are single test cases」：replace service and restore |

## test_http_mounts.py

共 4 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `HttpMountsTest` | `test_file_viewer_versions_extensions_and_order_conflicts` | 覆盖「A class whose instances are single test cases」：file viewer versions extensions and order conflicts |
| 2 | `HttpMountsTest` | `test_invalid_mounts_and_handlers_are_rejected` | 覆盖「A class whose instances are single test cases」：invalid mounts and handlers are rejected |
| 3 | `HttpMountsTest` | `test_unrelated_plugin_streams_public_files_without_host_branch` | 覆盖「A class whose instances are single test cases」：unrelated plugin streams public files without host branch |
| 4 | `HttpMountsTest` | `test_unrelated_provider_is_immutable_and_has_no_duplicate_url` | 覆盖「A class whose instances are single test cases」：unrelated provider is immutable and has no duplicate url |

## test_http_pool.py

共 15 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `HTTPPoolConfigurationTest` | `test_boot_registers_one_pool_and_router_supplies_it` | 覆盖「A class whose instances are single test cases」：boot registers one pool and router supplies it |
| 2 | `HTTPPoolConfigurationTest` | `test_client_scope_borrows_but_does_not_dispose_shared_pool` | 覆盖「A class whose instances are single test cases」：client scope borrows but does not dispose shared pool |
| 3 | `HTTPPoolConfigurationTest` | `test_host_configuration_and_unknown_keys` | 覆盖「A class whose instances are single test cases」：host configuration and unknown keys |
| 4 | `HTTPPoolConfigurationTest` | `test_invalid_limits_are_rejected` | 覆盖「A class whose instances are single test cases」：invalid limits are rejected |
| 5 | `HTTPPoolTest` | `test_cancel_waiter_does_not_kill_active_request` | 覆盖「A class whose instances are single test cases」：cancel waiter does not kill active request |
| 6 | `HTTPPoolTest` | `test_full_queue_fails_without_spawning_more_workers` | 覆盖「A class whose instances are single test cases」：full queue fails without spawning more workers |
| 7 | `HTTPPoolTest` | `test_idle_timeout_reclaims_worker` | 覆盖「A class whose instances are single test cases」：idle timeout reclaims worker |
| 8 | `HTTPPoolTest` | `test_late_cancel_and_release_cannot_affect_new_lease` | 覆盖「A class whose instances are single test cases」：late cancel and release cannot affect new lease |
| 9 | `HTTPPoolTest` | `test_sequential_requests_reuse_worker` | 覆盖「A class whose instances are single test cases」：sequential requests reuse worker |
| 10 | `HTTPPoolTest` | `test_shutdown_wakes_waiters_and_refuses_new_requests` | 覆盖「A class whose instances are single test cases」：shutdown wakes waiters and refuses new requests |
| 11 | `HTTPPoolTest` | `test_spawn_failure_releases_capacity_without_replaying` | 覆盖「A class whose instances are single test cases」：spawn failure releases capacity without replaying |
| 12 | `HTTPPoolTest` | `test_unhealthy_and_dead_idle_workers_are_replaced` | 覆盖「A class whose instances are single test cases」：unhealthy and dead idle workers are replaced |
| 13 | `HTTPPoolTest` | `test_wait_timeout_does_not_consume_another_slot` | 覆盖「A class whose instances are single test cases」：wait timeout does not consume another slot |
| 14 | `HTTPPoolTest` | `test_waiters_receive_worker_in_fifo_order` | 覆盖「A class whose instances are single test cases」：waiters receive worker in fifo order |
| 15 | `HTTPPoolTest` | `test_zero_pending_budget_still_admits_all_available_worker_slots` | 覆盖「A class whose instances are single test cases」：zero pending budget still admits all available worker slots |

## test_http_pool_concurrency.py

共 4 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `HTTPPoolConcurrencyTest` | `test_cancelled_summary_discards_partial_streamed_text` | 覆盖「A class whose instances are single test cases」：cancelled summary discards partial streamed text |
| 2 | `HTTPPoolConcurrencyTest` | `test_cancelled_title_discards_partial_text_without_retry` | 覆盖「A class whose instances are single test cases」：cancelled title discards partial text without retry |
| 3 | `HTTPPoolConcurrencyTest` | `test_run_scope_cancels_synchronous_auxiliary_http` | 覆盖「A class whose instances are single test cases」：run scope cancels synchronous auxiliary http |
| 4 | `HTTPPoolConcurrencyTest` | `test_twenty_requests_use_only_two_processes_without_crossed_responses` | 覆盖「A class whose instances are single test cases」：twenty requests use only two processes without crossed responses |

## test_http_route_slots.py

共 5 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `HttpRouteSlotsTest` | `test_default_bind_and_replace` | 覆盖「A class whose instances are single test cases」：default bind and replace |
| 2 | `HttpRouteSlotsTest` | `test_handler_dispatches_bound_route` | 覆盖「A class whose instances are single test cases」：handler dispatches bound route |
| 3 | `HttpRouteSlotsTest` | `test_path_is_injective` | 覆盖「A class whose instances are single test cases」：path is injective |
| 4 | `HttpRouteSlotsTest` | `test_post_slot_can_be_bound` | 覆盖「A class whose instances are single test cases」：post slot can be bound |
| 5 | `HttpRouteSlotsTest` | `test_slot_can_be_bound` | 覆盖「A class whose instances are single test cases」：slot can be bound |

## test_http_transport.py

共 13 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `HTTPTransportTest` | `test_both_provider_streams_reuse_worker_even_when_server_stays_open` | 覆盖「A class whose instances are single test cases」：both provider streams reuse worker even when server stays open |
| 2 | `HTTPTransportTest` | `test_http_error_keeps_status_headers_and_body` | 覆盖「A class whose instances are single test cases」：http error keeps status headers and body |
| 3 | `HTTPTransportTest` | `test_late_abort_cannot_kill_reused_worker_serving_next_request` | 覆盖「A class whose instances are single test cases」：late abort cannot kill reused worker serving next request |
| 4 | `HTTPTransportTest` | `test_mismatched_response_is_evicted_without_automatic_replay` | 覆盖「A class whose instances are single test cases」：mismatched response is evicted without automatic replay |
| 5 | `HTTPTransportTest` | `test_oversized_frame_evicts_worker_before_payload_read_without_replay` | 覆盖「A class whose instances are single test cases」：oversized frame evicts worker before payload read without replay |
| 6 | `HTTPTransportTest` | `test_request_bytes_headers_sse_and_process_cleanup` | 覆盖「A class whose instances are single test cases」：request bytes headers sse and process cleanup |
| 7 | `HTTPTransportTest` | `test_reused_worker_does_not_carry_credentials_or_cookies_between_requests` | 覆盖「A class whose instances are single test cases」：reused worker does not carry credentials or cookies between requests |
| 8 | `HTTPTransportTest` | `test_stop_before_http_headers_for_both_providers` | 覆盖「A class whose instances are single test cases」：stop before http headers for both providers |
| 9 | `HTTPTransportTest` | `test_stop_during_dns_and_tcp_connect` | 覆盖「A class whose instances are single test cases」：stop during dns and tcp connect |
| 10 | `HTTPTransportTest` | `test_stop_during_tls_handshake` | 覆盖「A class whose instances are single test cases」：stop during tls handshake |
| 11 | `HTTPTransportTest` | `test_stop_while_request_pipe_is_blocked` | 覆盖「A class whose instances are single test cases」：stop while request pipe is blocked |
| 12 | `HTTPTransportTest` | `test_stopping_one_transport_does_not_close_another` | 覆盖「A class whose instances are single test cases」：stopping one transport does not close another |
| 13 | `HTTPTransportTest` | `test_stream_total_timeout_kills_transport_process` | 覆盖「A class whose instances are single test cases」：stream total timeout kills transport process |

## test_http_wire.py

共 5 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `HTTPWireTest` | `test_invalid_header_is_rejected_before_reading_payload` | 覆盖「A class whose instances are single test cases」：invalid header is rejected before reading payload |
| 2 | `HTTPWireTest` | `test_large_and_empty_request_bodies_round_trip` | 覆盖「A class whose instances are single test cases」：large and empty request bodies round trip |
| 3 | `HTTPWireTest` | `test_oversized_write_never_publishes_a_partial_frame` | 覆盖「A class whose instances are single test cases」：oversized write never publishes a partial frame |
| 4 | `HTTPWireTest` | `test_request_body_rejects_mismatch_empty_progress_and_overflow` | 覆盖「A class whose instances are single test cases」：request body rejects mismatch empty progress and overflow |
| 5 | `HTTPWireTest` | `test_upstream_oversized_line_is_bounded_closed_and_reported` | 覆盖「A class whose instances are single test cases」：upstream oversized line is bounded closed and reported |

## test_http_worker.py

共 5 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `WorkerProtocolTest` | `test_completion_rules_only_match_declared_terminal` | 覆盖「A class whose instances are single test cases」：completion rules only match declared terminal |
| 2 | `WorkerProtocolTest` | `test_error_has_terminal_ack_and_closes_http_error_body` | 覆盖「A class whose instances are single test cases」：error has terminal ack and closes http error body |
| 3 | `WorkerProtocolTest` | `test_invalid_request_frame_never_opens_network` | 覆盖「A class whose instances are single test cases」：invalid request frame never opens network |
| 4 | `WorkerProtocolTest` | `test_success_closes_upstream_at_terminal_and_preserves_request_identity` | 覆盖「A class whose instances are single test cases」：success closes upstream at terminal and preserves request identity |
| 5 | `WorkerProtocolTest` | `test_test_worker_gate_blocks_before_dns_and_records_even_if_error_is_caught` | 覆盖「A class whose instances are single test cases」：test worker gate blocks before dns and records even if error is caught |

## test_image_embed.py

共 10 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `DerivedMessageShrinksTest` | `test_derived_message_carries_a_shrunk_image` | 端到端：进事实的是原图，派生给模型的是缩过的。 |
| 2 | `DerivedMessageShrinksTest` | `test_derived_message_keeps_plain_text_shape_when_no_attachment` | 覆盖「A class whose instances are single test cases」：derived message keeps plain text shape when no attachment |
| 3 | `EmbedBudgetTest` | `test_broken_base64_is_skipped` | 覆盖「A class whose instances are single test cases」：broken base64 is skipped |
| 4 | `EmbedBudgetTest` | `test_over_budget_becomes_skipped_not_dropped` | 超预算必须可察觉：进 skipped，由调用方转占位。 |
| 5 | `EmbedBudgetTest` | `test_within_budget_is_embedded` | 覆盖「A class whose instances are single test cases」：within budget is embedded |
| 6 | `ShrinkImageTest` | `test_extreme_aspect_ratio_survives` | 横幅截图（本仓的真实用例：492×42 的工具条）不该被搞坏。 |
| 7 | `ShrinkImageTest` | `test_garbage_bytes_are_returned_as_is` | 判据：缩放是优化，解不开就原样发，不能让图片发不出去。 |
| 8 | `ShrinkImageTest` | `test_large_image_is_shrunk_to_max_side` | 覆盖「A class whose instances are single test cases」：large image is shrunk to max side |
| 9 | `ShrinkImageTest` | `test_mime_is_detected_from_content` | 网关以文件实际内容判格式，本模块同样按内容判。 |
| 10 | `ShrinkImageTest` | `test_small_image_is_left_alone` | 本来就小的图不该被重编码 —— 白白损失质量。 |

## test_image_tool.py

共 28 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `AttachmentReferenceTest` | `test_placeholder_has_attachment_reference_and_request_cleans_it` | 覆盖「A class whose instances are single test cases」：placeholder has attachment reference and request cleans it |
| 2 | `AttachmentReferenceTest` | `test_read_image_accepts_attachment_id_from_current_store` | 覆盖「A class whose instances are single test cases」：read image accepts attachment id from current store |
| 3 | `AttachmentReferenceTest` | `test_read_image_rejects_repeated_attachment_in_same_turn` | 覆盖「A class whose instances are single test cases」：read image rejects repeated attachment in same turn |
| 4 | `BuildToolPartsTest` | `test_over_budget_reports_note` | 超预算不能静默丢 —— 工具得能告诉模型"有图但没带上"。 |
| 5 | `BuildToolPartsTest` | `test_parts_and_no_note_within_budget` | 覆盖「工具附件 → 块 + 超限说明（工具侧的正文不该被占位文字污染）」：parts and no note within budget |
| 6 | `DescribeImageTest` | `test_gif_size` | 覆盖「尺寸解析不依赖 Pillow —— 它是可选依赖，报尺寸是基本功能」：gif size |
| 7 | `DescribeImageTest` | `test_png_size` | 覆盖「尺寸解析不依赖 Pillow —— 它是可选依赖，报尺寸是基本功能」：png size |
| 8 | `DescribeImageTest` | `test_unknown_bytes_report_no_mime` | 非图片内容：报空 mime、尺寸 0，不抛。 |
| 9 | `PipelineCarriesAttachmentsTest` | `test_attachments_survive_pipeline` | 覆盖「管道把返回值上的附件搬进结果信封，工具不必自己知道 call_id」：attachments survive pipeline |
| 10 | `PipelineCarriesAttachmentsTest` | `test_plain_return_has_no_attachments` | 普通返回值（dict / 字符串）不该凭空多出附件字段。 |
| 11 | `ReadImageToolTest` | `test_default_keeps_original_size` | 默认不缩放：按图定位坐标的场景不能悄悄改尺寸。 |
| 12 | `ReadImageToolTest` | `test_empty_file_raises` | 覆盖「工具本体：成功给附件，失败给结构化错误」：empty file raises |
| 13 | `ReadImageToolTest` | `test_empty_path_raises` | 覆盖「工具本体：成功给附件，失败给结构化错误」：empty path raises |
| 14 | `ReadImageToolTest` | `test_explicit_max_side_reports_scale` | 显式缩放时必须回报换算比例 —— 否则模型按图上像素操作会全错。 |
| 15 | `ReadImageToolTest` | `test_missing_file_raises` | 覆盖「工具本体：成功给附件，失败给结构化错误」：missing file raises |
| 16 | `ReadImageToolTest` | `test_non_image_raises` | 按内容判定：改了扩展名的文本文件不该被当成图片发出去。 |
| 17 | `ReadImageToolTest` | `test_projection_keeps_tool_chosen_size` | 进模型的那一份不再二次缩放：摘要里的实发尺寸就是模型看到的尺寸。 |
| 18 | `ReadImageToolTest` | `test_reads_png_and_summarizes` | 覆盖「工具本体：成功给附件，失败给结构化错误」：reads png and summarizes |
| 19 | `StripProtectsToolImagesTest` | `test_excess_tool_image_is_stripped` | 超出总量闸的老工具图要被剥掉：不限量会随会话线性膨胀。 |
| 20 | `StripProtectsToolImagesTest` | `test_fifo_keeps_new_tool_image_and_drops_oldest_user_image` | 9 张用户图 + 刚读的工具图：最新的工具图保留，最老的用户图被剥。 |
| 21 | `StripProtectsToolImagesTest` | `test_newest_tool_image_wins_over_older_user_image` | 较新的工具图同样按先进先出保留，不因是工具图就被压低优先级。 |
| 22 | `StripProtectsToolImagesTest` | `test_newest_user_image_wins_over_older_tool_image` | 配额只够一张时按时间先进先出，较新的用户图保留。 |
| 23 | `StripProtectsToolImagesTest` | `test_old_tool_image_survives_turn_window` | 轮次窗口不剥工具图：老工具图不是"重复内联的老用户图"， 它只由总量闸管。窗口只影响用户图。 |
| 24 | `StripProtectsToolImagesTest` | `test_tool_image_counts_toward_max` | 工具图占总量配额：不限量会让请求体随会话线性膨胀。 |
| 25 | `StripProtectsToolImagesTest` | `test_tool_image_with_no_user_images_survives` | 纯工具图（用户没发图）必须留着 —— 否则模型永远看不到工具读的图。 |
| 26 | `ToolContentTest` | `test_empty_text_with_image_gets_placeholder` | 空正文 + 有图：补一句说明，而不是发一个只有图片的 content。 |
| 27 | `ToolContentTest` | `test_no_attachments_keeps_string` | 没图时保持字符串：多模态数组会让请求体无谓变大，也改变既有形态。 |
| 28 | `ToolContentTest` | `test_with_image_becomes_array` | 覆盖「工具消息 content 的三态：无图 / 有图 / 只有图」：with image becomes array |

## test_image_turns.py

共 23 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ConfigWiringTest` | `test_app_carries_the_value` | 覆盖「配置项 `[context] image_turns` / `image_max` 一路到模型模…」：app carries the value |
| 2 | `ConfigWiringTest` | `test_default_config_value` | 覆盖「配置项 `[context] image_turns` / `image_max` 一路到模型模…」：default config value |
| 3 | `ConfigWiringTest` | `test_module_receives_the_value` | 覆盖「配置项 `[context] image_turns` / `image_max` 一路到模型模…」：module receives the value |
| 4 | `DefaultBoundedTest` | `test_default_is_bounded` | 覆盖「默认带图窗口有界：不传参数也会剥掉旧图，避免请求体膨胀」：default is bounded |
| 5 | `DefaultBoundedTest` | `test_narrow_window_strips` | 配小 image_turns 即按用户轮剥图。 |
| 6 | `StripByTotalCapTest` | `test_cap_and_turns_apply_together` | 轮数先裁掉窗口外，窗口内再按总量裁。 |
| 7 | `StripByTotalCapTest` | `test_cap_keeps_the_most_recent_turn_first` | 五张的额度：最近一轮三张全保，剩两张给倒数第二轮，最老的一轮全舍。 |
| 8 | `StripByTotalCapTest` | `test_default_call_applies_bounded_defaults` | 默认保留最近 1 轮；20 张里只留最新回合的 4 张。 |
| 9 | `StripByTotalCapTest` | `test_default_cap_is_eight` | 覆盖「轮数之外的第二道闸：总数上限，按时间先进先出」：default cap is eight |
| 10 | `StripByTotalCapTest` | `test_negative_cap_means_no_limit` | 覆盖「轮数之外的第二道闸：总数上限，按时间先进先出」：negative cap means no limit |
| 11 | `StripByTotalCapTest` | `test_oldest_turn_is_dropped_whole_before_touching_newer` | 覆盖「轮数之外的第二道闸：总数上限，按时间先进先出」：oldest turn is dropped whole before touching newer |
| 12 | `StripByTotalCapTest` | `test_one_turn_over_the_cap_keeps_the_tail_of_that_turn` | 一轮本身就超上限：留靠后的那几张（同一轮内后发的更可能是"这张图"）。 |
| 13 | `StripByTotalCapTest` | `test_placeholder_counts_the_dropped_blocks` | 覆盖「轮数之外的第二道闸：总数上限，按时间先进先出」：placeholder counts the dropped blocks |
| 14 | `StripByTotalCapTest` | `test_within_cap_touches_nothing` | 覆盖「轮数之外的第二道闸：总数上限，按时间先进先出」：within cap touches nothing |
| 15 | `StripByTotalCapTest` | `test_zero_cap_drops_everything` | 覆盖「轮数之外的第二道闸：总数上限，按时间先进先出」：zero cap drops everything |
| 16 | `StripByTurnTest` | `test_defaults_are_bounded` | 模块默认值有界：最近 1 轮、最多 8 张。 |
| 17 | `StripByTurnTest` | `test_image_only_turn_keeps_a_placeholder` | 被剥的那轮如果只有图没有字，占位不能是空串（空 content 会被 API 拒）。 |
| 18 | `StripByTurnTest` | `test_keeps_only_recent_turns` | 覆盖「按轮保留，不是按张」：keeps only recent turns |
| 19 | `StripByTurnTest` | `test_negative_means_no_limit` | 覆盖「按轮保留，不是按张」：negative means no limit |
| 20 | `StripByTurnTest` | `test_one_turn_with_three_images_counts_as_one_turn` | 一轮三张 = 一轮；不该因为张数多就把这一轮挤掉。 |
| 21 | `StripByTurnTest` | `test_text_only_messages_are_untouched` | 覆盖「按轮保留，不是按张」：text only messages are untouched |
| 22 | `StripByTurnTest` | `test_within_limit_is_untouched` | 覆盖「按轮保留，不是按张」：within limit is untouched |
| 23 | `StripByTurnTest` | `test_zero_turns_drops_every_image` | 覆盖「按轮保留，不是按张」：zero turns drops every image |

## test_import_graph.py

共 5 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `DependencyGraphTest` | `test_entry_is_the_top_layer` | 覆盖「当前仓库必须零违规、零强连通分量」：entry is the top layer |
| 2 | `DependencyGraphTest` | `test_entry_may_import_the_composition_root` | 入口层是唯一允许导入装配根的地方（这正是它存在的理由）。 |
| 3 | `DependencyGraphTest` | `test_no_cycles` | 覆盖「当前仓库必须零违规、零强连通分量」：no cycles |
| 4 | `DependencyGraphTest` | `test_no_direction_violations` | 覆盖「当前仓库必须零违规、零强连通分量」：no direction violations |
| 5 | `DependencyGraphTest` | `test_shell_does_not_import_the_composition_root` | 运行期导入壳层不应把装配根拉进 `sys.modules`。 |

## test_invest_tools.py

共 28 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `BatchERegistrationTest` | `test_archive_declares_write_path_keys` | 覆盖「工具注册链路（六个来源共 12 件）+ 门控预览名单一致性」：archive declares write path keys |
| 2 | `BatchERegistrationTest` | `test_batch_e_plugins_register` | 覆盖「工具注册链路（六个来源共 12 件）+ 门控预览名单一致性」：batch e plugins register |
| 3 | `FileSearchTest` | `test_blank_pattern_raises` | 空 pattern 报错，不要静默把每个位置都当成命中。 |
| 4 | `FileSearchTest` | `test_context_and_gitignore` | 覆盖「大目录内容搜索」：context and gitignore |
| 5 | `FileSearchTest` | `test_limit` | 覆盖「大目录内容搜索」：limit |
| 6 | `FindInFileTest` | `test_blank_pattern_says_what_to_fix` | 字面模式 pattern 为空：只说 pattern 本身该怎么改。 |
| 7 | `FindInFileTest` | `test_literal_or_and_occurrence` | 覆盖「单文件定位」：literal or and occurrence |
| 8 | `FindInFileTest` | `test_missing_file_is_not_reported_as_dir` | 文件不存在与传了目录必须分开报，不能混成「不是已存在文件」。 |
| 9 | `FindInFileTest` | `test_not_found_and_out_of_range` | 覆盖「单文件定位」：not found and out of range |
| 10 | `FindInFileTest` | `test_path_is_dir_points_to_directory_tools` | path 传了目录：说清本工具只处理单文件，并指向能搜目录的工具。 |
| 11 | `FindInFileTest` | `test_regex_invalid` | 覆盖「单文件定位」：regex invalid |
| 12 | `FindInFileTest` | `test_region_and_rowcols` | 覆盖「单文件定位」：region and rowcols |
| 13 | `OcrAndArchiveTest` | `test_archive_list_create_extract` | 覆盖「image_ocr / archive」：archive list create extract |
| 14 | `OcrAndArchiveTest` | `test_archive_unknown_format` | 覆盖「image_ocr / archive」：archive unknown format |
| 15 | `OcrAndArchiveTest` | `test_ocr_region_validation_and_dependency` | 覆盖「image_ocr / archive」：ocr region validation and dependency |
| 16 | `RegexLocateTest` | `test_blank_pattern_raises` | 空 pattern 报错：空正则会命中每个位置。 |
| 17 | `RegexLocateTest` | `test_directory_recursive_and_glob` | 覆盖「单文件/目录正则定位」：directory recursive and glob |
| 18 | `RegexLocateTest` | `test_invalid_regex_and_limit` | 覆盖「单文件/目录正则定位」：invalid regex and limit |
| 19 | `RegexLocateTest` | `test_limit_truncation` | 覆盖「单文件/目录正则定位」：limit truncation |
| 20 | `SystemToolsTest` | `test_git_workspace_modes` | 覆盖「unified_diagnose / git_workspace」：git workspace modes |
| 21 | `SystemToolsTest` | `test_unified_diagnose_red_green` | 覆盖「unified_diagnose / git_workspace」：unified diagnose red green |
| 22 | `TextDataToolsTest` | `test_data_table_csv_actions` | 覆盖「text_diff / data_table」：data table csv actions |
| 23 | `TextDataToolsTest` | `test_data_table_xlsx_dependency_path` | 覆盖「text_diff / data_table」：data table xlsx dependency path |
| 24 | `TextDataToolsTest` | `test_text_diff_file_vs_text` | 覆盖「text_diff / data_table」：text diff file vs text |
| 25 | `WebToolsTest` | `test_fetch_acceptance_failure_keeps_data` | 覆盖「web_fetch / web_fetch_render」：fetch acceptance failure keeps data |
| 26 | `WebToolsTest` | `test_fetch_invalid_scheme` | 覆盖「web_fetch / web_fetch_render」：fetch invalid scheme |
| 27 | `WebToolsTest` | `test_fetch_ok_and_checks` | 覆盖「web_fetch / web_fetch_render」：fetch ok and checks |
| 28 | `WebToolsTest` | `test_render_dependency_path` | 覆盖「web_fetch / web_fetch_render」：render dependency path |

## test_kb_plugin.py

共 50 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ContextSourcesTest` | `test_exception_isolated` | 覆盖「A class whose instances are single test cases」：exception isolated |
| 2 | `ContextSourcesTest` | `test_order_and_disposer` | 覆盖「A class whose instances are single test cases」：order and disposer |
| 3 | `ContextSourcesTest` | `test_validation_and_empty_filter` | 覆盖「A class whose instances are single test cases」：validation and empty filter |
| 4 | `InjectionTest` | `test_pipeline_refresh_and_replace` | 覆盖「A class whose instances are single test cases」：pipeline refresh and replace |
| 5 | `InjectionTest` | `test_turn_end_to_end_injection` | 覆盖「A class whose instances are single test cases」：turn end to end injection |
| 6 | `KBConfigTest` | `test_config_lives_in_the_plugin_directory` | 配置跟着插件走，不在内核的 `config.ini` 里。 |
| 7 | `KBConfigTest` | `test_disabled_kb_returns_empty` | 覆盖「本插件配置（`plugins/knowledge/plugin-config.ini`）读取」：disabled kb returns empty |
| 8 | `KBConfigTest` | `test_existing_dir_enables` | 覆盖「本插件配置（`plugins/knowledge/plugin-config.ini`）读取」：existing dir enables |
| 9 | `KBConfigTest` | `test_missing_file_disables` | 覆盖「本插件配置（`plugins/knowledge/plugin-config.ini`）读取」：missing file disables |
| 10 | `KBConfigTest` | `test_missing_section_disables` | 覆盖「本插件配置（`plugins/knowledge/plugin-config.ini`）读取」：missing section disables |
| 11 | `KBConfigTest` | `test_nonexistent_dir_disables_without_error` | 覆盖「本插件配置（`plugins/knowledge/plugin-config.ini`）读取」：nonexistent dir disables without error |
| 12 | `KBConfigTest` | `test_values_tolerate_quotes_and_blank_lines` | 覆盖「本插件配置（`plugins/knowledge/plugin-config.ini`）读取」：values tolerate quotes and blank lines |
| 13 | `KBRuntimeTest` | `test_build_skips_over_limit_after_check` | 覆盖「A class whose instances are single test cases」：build skips over limit after check |
| 14 | `KBRuntimeTest` | `test_build_system_messages_and_count` | 覆盖「A class whose instances are single test cases」：build system messages and count |
| 15 | `KBRuntimeTest` | `test_disabled_when_root_missing` | 覆盖「A class whose instances are single test cases」：disabled when root missing |
| 16 | `KBRuntimeTest` | `test_file_allowed_size_and_hidden` | 覆盖「A class whose instances are single test cases」：file allowed size and hidden |
| 17 | `KBRuntimeTest` | `test_get_checked_single_cid_recovery` | 覆盖「A class whose instances are single test cases」：get checked single cid recovery |
| 18 | `KBRuntimeTest` | `test_list_files_excludes_hidden_and_pycache` | 覆盖「A class whose instances are single test cases」：list files excludes hidden and pycache |
| 19 | `KBRuntimeTest` | `test_persist_and_reload` | 覆盖「A class whose instances are single test cases」：persist and reload |
| 20 | `KBRuntimeTest` | `test_read_text_plain_and_bad_bytes` | 覆盖「A class whose instances are single test cases」：read text plain and bad bytes |
| 21 | `KBRuntimeTest` | `test_read_text_xlsx_fake_lib` | 覆盖「A class whose instances are single test cases」：read text xlsx fake lib |
| 22 | `KBRuntimeTest` | `test_read_text_xlsx_missing_lib` | 覆盖「A class whose instances are single test cases」：read text xlsx missing lib |
| 23 | `KBRuntimeTest` | `test_resource_directory_lines_configured` | 覆盖「A class whose instances are single test cases」：resource directory lines configured |
| 24 | `KBRuntimeTest` | `test_resource_directory_lines_unconfigured` | 覆盖「A class whose instances are single test cases」：resource directory lines unconfigured |
| 25 | `KBRuntimeTest` | `test_safe_resolve_boundaries` | 覆盖「A class whose instances are single test cases」：safe resolve boundaries |
| 26 | `KBRuntimeTest` | `test_set_checked_replace_filter_clear` | 覆盖「A class whose instances are single test cases」：set checked replace filter clear |
| 27 | `KnowledgeExtraSuffixesTest` | `test_config_key_is_read_and_used` | 覆盖「配置 `extra_suffixes`：英文逗号分隔，追加可收录的扩展名」：config key is read and used |
| 28 | `KnowledgeExtraSuffixesTest` | `test_extra_extends_the_whitelist` | 覆盖「配置 `extra_suffixes`：英文逗号分隔，追加可收录的扩展名」：extra extends the whitelist |
| 29 | `KnowledgeExtraSuffixesTest` | `test_missing_key_keeps_default_whitelist` | 覆盖「配置 `extra_suffixes`：英文逗号分隔，追加可收录的扩展名」：missing key keeps default whitelist |
| 30 | `KnowledgeExtraSuffixesTest` | `test_parse_forms` | 覆盖「配置 `extra_suffixes`：英文逗号分隔，追加可收录的扩展名」：parse forms |
| 31 | `KnowledgeTextOnlyTest` | `test_binary_is_neither_listed_nor_selectable` | 覆盖「知识库只收文本类文件：非文本不列、不可勾（读出来是替换字符与 NUL，只占预算）」：binary is neither listed nor selectable |
| 32 | `KnowledgeTextOnlyTest` | `test_runtime_rejects_binary_check` | 覆盖「知识库只收文本类文件：非文本不列、不可勾（读出来是替换字符与 NUL，只占预算）」：runtime rejects binary check |
| 33 | `KnowledgeTextOnlyTest` | `test_text_suffix_rules` | 覆盖「知识库只收文本类文件：非文本不列、不可勾（读出来是替换字符与 NUL，只占预算）」：text suffix rules |
| 34 | `PluginConfigIsolationTest` | `test_each_plugin_reads_its_own_config_file` | 覆盖「内核 `config.ini` 只含内核设置；插件设置在插件自己目录下的 plugin-conf…」：each plugin reads its own config file |
| 35 | `PluginConfigIsolationTest` | `test_kernel_templates_have_no_plugin_section` | 覆盖「内核 `config.ini` 只含内核设置；插件设置在插件自己目录下的 plugin-conf…」：kernel templates have no plugin section |
| 36 | `PluginConfigIsolationTest` | `test_skills_dir_comes_from_its_own_config` | 覆盖「内核 `config.ini` 只含内核设置；插件设置在插件自己目录下的 plugin-conf…」：skills dir comes from its own config |
| 37 | `PluginPanelRenderContractTest` | `test_knowledge_panel_matches_composite_dom_id` | 壳层广播的 panel 是 `knowledge__kb`，不能只认逻辑 id `kb`。 |
| 38 | `PluginPanelRenderContractTest` | `test_open_pane_broadcasts_panel_opened` | 覆盖「插件脚本只载一次，所以面板渲染必须由 `ai-agent:panel-opened` 驱动」：open pane broadcasts panel opened |
| 39 | `PluginPanelRenderContractTest` | `test_panel_has_a_refresh_button_on_the_subtitle` | 小标题右侧一个刷新：知识库目录是外部目录，不重开面板也要能取到新文件。 |
| 40 | `PluginPanelRenderContractTest` | `test_panels_render_on_the_event` | 覆盖「插件脚本只载一次，所以面板渲染必须由 `ai-agent:panel-opened` 驱动」：panels render on the event |
| 41 | `PluginPanelRenderContractTest` | `test_refresh_handler_re_renders` | 覆盖「插件脚本只载一次，所以面板渲染必须由 `ai-agent:panel-opened` 驱动」：refresh handler re renders |
| 42 | `PluginSourceContractTest` | `test_disposer_removes_the_source` | 覆盖「插件注入源的契约：注册进「知识库」段、每回合刷新、disposer 后消失」：disposer removes the source |
| 43 | `PluginSourceContractTest` | `test_plugin_sources_do_not_touch_the_kernel` | 插件来源只经注册表进出；内核不持有插件对象。 |
| 44 | `PluginSourceContractTest` | `test_segments_carry_their_own_name_and_prefix` | 段名与注入前缀由来源声明：内核不解释正文是什么。 |
| 45 | `PluginSourceContractTest` | `test_source_is_refreshed_every_turn` | 注入源每回合都重读：第 2 回合改内容，请求里立刻反映。 |
| 46 | `PluginSourceContractTest` | `test_source_text_lands_in_the_knowledge_block` | 覆盖「插件注入源的契约：注册进「知识库」段、每回合刷新、disposer 后消失」：source text lands in the knowledge block |
| 47 | `PluginSourceContractTest` | `test_two_sources_of_one_plugin_stay_separate` | 同一插件可以贡献多段：数量按位置对，不互相覆盖。 |
| 48 | `SkillsConfigSourceTest` | `test_plugin_dir_has_no_own_config` | 覆盖「Skills 设置只有工程 config.ini 一处来源（插件目录下没有同名配置）」：plugin dir has no own config |
| 49 | `SkillsConfigSourceTest` | `test_reader_reads_the_project_config` | 覆盖「Skills 设置只有工程 config.ini 一处来源（插件目录下没有同名配置）」：reader reads the project config |
| 50 | `SkillsConfigSourceTest` | `test_reader_takes_a_given_ini` | 覆盖「Skills 设置只有工程 config.ini 一处来源（插件目录下没有同名配置）」：reader takes a given ini |

## test_layout_min_width.py

共 2 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ChatMinWidthTest` | `test_chat_allows_narrow_layout` | 覆盖「对话区可随窗口缩窄，控件通过换行避免越界」：chat allows narrow layout |
| 2 | `ChatMinWidthTest` | `test_composer_footer_wraps` | 覆盖「对话区可随窗口缩窄，控件通过换行避免越界」：composer footer wraps |

## test_media_http.py

共 7 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `MediaHTTPTest` | `test_conditions_empty_files_and_safe_types` | 覆盖「A class whose instances are single test cases」：conditions empty files and safe types |
| 2 | `MediaHTTPTest` | `test_eight_independent_ranges_and_chat_health_remain_responsive` | 覆盖「A class whose instances are single test cases」：eight independent ranges and chat health remain responsive |
| 3 | `MediaHTTPTest` | `test_hot_unload_reload_and_leased_request_keep_consistent_routes` | 覆盖「A class whose instances are single test cases」：hot unload reload and leased request keep consistent routes |
| 4 | `MediaHTTPTest` | `test_info_head_and_full_content` | 覆盖「A class whose instances are single test cases」：info head and full content |
| 5 | `MediaHTTPTest` | `test_permissions_missing_paths_and_authentication` | 覆盖「A class whose instances are single test cases」：permissions missing paths and authentication |
| 6 | `MediaHTTPTest` | `test_ranges_and_invalid_boundaries` | 覆盖「A class whose instances are single test cases」：ranges and invalid boundaries |
| 7 | `MediaHTTPTest` | `test_workspace_media_and_method_permissions` | 覆盖「A class whose instances are single test cases」：workspace media and method permissions |

## test_media_viewer_ui.py

共 5 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `MediaViewerUITest` | `test_each_full_path_owns_a_named_tab_and_reopen_preserves_playback` | 覆盖「A class whose instances are single test cases」：each full path owns a named tab and reopen preserves playback |
| 2 | `MediaViewerUITest` | `test_image_dimensions_error_and_foreign_script_registration` | 覆盖「A class whose instances are single test cases」：image dimensions error and foreign script registration |
| 3 | `MediaViewerUITest` | `test_late_response_cannot_replace_new_file_and_unload_is_scoped` | 覆盖「A class whose instances are single test cases」：late response cannot replace new file and unload is scoped |
| 4 | `MediaViewerUITest` | `test_open_before_catalog_waits_and_closed_pending_panel_never_reopens` | 覆盖「A class whose instances are single test cases」：open before catalog waits and closed pending panel never reopens |
| 5 | `MediaViewerUITest` | `test_original_controls_metadata_pause_and_close_release` | 覆盖「A class whose instances are single test cases」：original controls metadata pause and close release |

## test_mode_note.py

共 13 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ModeIsNotPersistedTest` | `test_mode_note_is_system_role` | 模式说明不是用户发言：控制台里它不该被当成用户消息。 |
| 2 | `ModeIsNotPersistedTest` | `test_no_event_carries_the_mode_note` | 覆盖「模式说明只存在于发给模型的那一份：不落记录、不发事件」：no event carries the mode note |
| 3 | `ModeTailShapeTest` | `test_empty_note_changes_nothing` | 覆盖「模式说明是请求的最后一条，且不改动别处」：empty note changes nothing |
| 4 | `ModeTailShapeTest` | `test_existing_runtime_tail_is_replaced_not_duplicated` | 同一上下文再次装配时，旧临时尾条要被替换，不能叠成两条。 |
| 5 | `ModeTailShapeTest` | `test_input_list_is_not_mutated` | 覆盖「模式说明是请求的最后一条，且不改动别处」：input list is not mutated |
| 6 | `ModeTailShapeTest` | `test_note_is_appended_last` | 覆盖「模式说明是请求的最后一条，且不改动别处」：note is appended last |
| 7 | `ModeTailShapeTest` | `test_note_works_after_multimodal_tail` | 最后一条是多模态数组时也必须能附加（不能拼坏它的结构）。 |
| 8 | `ModeTailShapeTest` | `test_switching_mode_changes_only_the_tail` | 覆盖「模式说明是请求的最后一条，且不改动别处」：switching mode changes only the tail |
| 9 | `SystemPromptHasNoModeTest` | `test_explicit_system_prompt_gets_no_note` | 调用方自己给的系统提示：模式怎么表达由他决定，不另加。 |
| 10 | `SystemPromptHasNoModeTest` | `test_mode_note_still_differs_per_mode` | 覆盖「模式段必须从系统提示词里出去」：mode note still differs per mode |
| 11 | `SystemPromptHasNoModeTest` | `test_resolved_system_prompt_has_no_mode` | 覆盖「模式段必须从系统提示词里出去」：resolved system prompt has no mode |
| 12 | `SystemPromptHasNoModeTest` | `test_split_helper_drops_the_mode_section` | 覆盖「模式段必须从系统提示词里出去」：split helper drops the mode section |
| 13 | `SystemPromptHasNoModeTest` | `test_switching_mode_keeps_system_prompt_byte_identical` | 覆盖「模式段必须从系统提示词里出去」：switching mode keeps system prompt byte identical |

## test_model_catalog.py

共 21 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `CatalogSourceTest` | `test_disposer_removes_only_its_own_source` | 覆盖「目录来源：来源名即权威标识，disposer 幂等回收，回调热读」：disposer removes only its own source |
| 2 | `CatalogSourceTest` | `test_hot_read_callback_is_accepted` | 覆盖「目录来源：来源名即权威标识，disposer 幂等回收，回调热读」：hot read callback is accepted |
| 3 | `CatalogSourceTest` | `test_plugin_name_becomes_the_catalog_source` | 覆盖「目录来源：来源名即权威标识，disposer 幂等回收，回调热读」：plugin name becomes the catalog source |
| 4 | `ModelCatalogTest` | `test_default_prefers_flag_then_first` | 覆盖「A class whose instances are single test cases」：default prefers flag then first |
| 5 | `ModelCatalogTest` | `test_disposer_is_scoped_to_its_own_registration` | 覆盖「A class whose instances are single test cases」：disposer is scoped to its own registration |
| 6 | `ModelCatalogTest` | `test_duplicate_ids_reject_the_whole_batch` | 覆盖「A class whose instances are single test cases」：duplicate ids reject the whole batch |
| 7 | `ModelCatalogTest` | `test_empty_replacement_flips_authoritative` | 覆盖「A class whose instances are single test cases」：empty replacement flips authoritative |
| 8 | `ModelCatalogTest` | `test_hot_read_duplicate_ids_fall_back_to_last_good` | 覆盖「A class whose instances are single test cases」：hot read duplicate ids fall back to last good |
| 9 | `ModelCatalogTest` | `test_hot_read_failure_keeps_last_good_entries` | 覆盖「A class whose instances are single test cases」：hot read failure keeps last good entries |
| 10 | `ModelCatalogTest` | `test_hot_read_is_re_evaluated_each_snapshot` | 覆盖「A class whose instances are single test cases」：hot read is re evaluated each snapshot |
| 11 | `ModelCatalogTest` | `test_replacing_source_drops_removed_models` | 覆盖「A class whose instances are single test cases」：replacing source drops removed models |
| 12 | `ModelCatalogTest` | `test_second_distinct_source_is_rejected_without_clobbering` | 覆盖「A class whose instances are single test cases」：second distinct source is rejected without clobbering |
| 13 | `ModelCatalogTest` | `test_unconfigured_catalog_is_empty_and_not_authoritative` | 覆盖「A class whose instances are single test cases」：unconfigured catalog is empty and not authoritative |
| 14 | `ModelCatalogTest` | `test_unknown_provider_only_means_not_authoritative` | 覆盖「A class whose instances are single test cases」：unknown provider only means not authoritative |
| 15 | `ModelCatalogTest` | `test_unknown_provider_skips_only_that_entry` | 覆盖「A class whose instances are single test cases」：unknown provider skips only that entry |
| 16 | `ModelEntryTest` | `test_bad_options_json_degrades_to_empty` | 覆盖「A class whose instances are single test cases」：bad options json degrades to empty |
| 17 | `ModelEntryTest` | `test_options_are_canonical_and_isolated` | 覆盖「A class whose instances are single test cases」：options are canonical and isolated |
| 18 | `ProviderCacheTest` | `test_option_change_invalidates_the_cached_provider` | 覆盖「A class whose instances are single test cases」：option change invalidates the cached provider |
| 19 | `ProviderCacheTest` | `test_provider_is_built_once_per_entry` | 覆盖「A class whose instances are single test cases」：provider is built once per entry |
| 20 | `ProviderCacheTest` | `test_unknown_model_id_returns_none` | 覆盖「A class whose instances are single test cases」：unknown model id returns none |
| 21 | `SnapshotShapeTest` | `test_entry_lookup_ignores_surrounding_whitespace` | 覆盖「A class whose instances are single test cases」：entry lookup ignores surrounding whitespace |

## test_model_degeneration.py

共 8 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `DegeneratePredicateTest` | `test_periodic_loop_is_detected` | 覆盖「A class whose instances are single test cases」：periodic loop is detected |
| 2 | `DegeneratePredicateTest` | `test_short_loop_stays_below_the_floor` | 覆盖「A class whose instances are single test cases」：short loop stays below the floor |
| 3 | `DegeneratePredicateTest` | `test_tool_call_clears_the_verdict` | 覆盖「A class whose instances are single test cases」：tool call clears the verdict |
| 4 | `DegeneratePredicateTest` | `test_varied_reasoning_is_kept` | 去重字符占比高的正常推理不得被误判。 |
| 5 | `DegeneratePredicateTest` | `test_visible_text_clears_the_verdict` | 覆盖「A class whose instances are single test cases」：visible text clears the verdict |
| 6 | `DegenerateRoundTest` | `test_degenerate_round_halts_without_writing_message` | 覆盖「A class whose instances are single test cases」：degenerate round halts without writing message |
| 7 | `DegenerateRoundTest` | `test_normal_round_still_writes_message` | 覆盖「A class whose instances are single test cases」：normal round still writes message |
| 8 | `DegenerateRoundTest` | `test_usage_travels_back_for_calibration` | 覆盖「A class whose instances are single test cases」：usage travels back for calibration |

## test_model_provider.py

共 41 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `AppModelConfigTest` | `test_catalog_snapshot_failure_is_non_authoritative` | 覆盖「装配层的模型来源状态：目录接管、回落与清空」：catalog snapshot failure is non authoritative |
| 2 | `AppModelConfigTest` | `test_known_session_model_is_kept` | 覆盖「装配层的模型来源状态：目录接管、回落与清空」：known session model is kept |
| 3 | `AppModelConfigTest` | `test_model_catalog_is_optional` | 覆盖「装配层的模型来源状态：目录接管、回落与清空」：model catalog is optional |
| 4 | `AppModelConfigTest` | `test_model_config_reports_source_and_degrade` | 覆盖「装配层的模型来源状态：目录接管、回落与清空」：model config reports source and degrade |
| 5 | `AppModelConfigTest` | `test_refresh_switches_catalog_on_and_off` | 插件装卸必须重算权威：目录接管时刷新路由，注销后回退且清空清单。 |
| 6 | `AppModelConfigTest` | `test_reload_is_ignored_when_catalog_is_authoritative` | 覆盖「装配层的模型来源状态：目录接管、回落与清空」：reload is ignored when catalog is authoritative |
| 7 | `AppModelConfigTest` | `test_reload_without_catalog_returns_plugin_managed_note` | 覆盖「装配层的模型来源状态：目录接管、回落与清空」：reload without catalog returns plugin managed note |
| 8 | `AppModelConfigTest` | `test_unknown_session_model_falls_back_to_default` | 旧标签页拿着已删除的模型 id 时，读取点收敛到默认值并写回。 |
| 9 | `AvailableModelsWireTest` | `test_current_model_is_always_in_the_list` | `model` 必须在清单里，否则 UI 的白名单校验会丢弃它（顶栏永远"加载中"）。 |
| 10 | `AvailableModelsWireTest` | `test_health_does_not_invent_a_model_in_degraded_state` | `none` 时不能拿 provider 的占位模型充数：那个 id 实际选不了。 |
| 11 | `AvailableModelsWireTest` | `test_health_lists_all_configured_models` | 覆盖「`/health` 的 `allowed_models` 必须给出完整清单」：health lists all configured models |
| 12 | `AvailableModelsWireTest` | `test_shell_health_also_lists_all_models` | 覆盖「`/health` 的 `allowed_models` 必须给出完整清单」：shell health also lists all models |
| 13 | `CatalogAuthorityAtAssemblyTest` | `test_catalog_entries_become_the_model_list` | 覆盖「插件目录一旦权威，装配末尾就把模型清单与路由策略换成目录的」：catalog entries become the model list |
| 14 | `ImagesAlwaysReachTheWireTest` | `test_image_block_survives_into_the_payload` | 覆盖「图片一律原样发给模型 —— 不按模型名猜能力、不做降级剥图」：image block survives into the payload |
| 15 | `ImagesAlwaysReachTheWireTest` | `test_plain_text_message_is_untouched` | 覆盖「图片一律原样发给模型 —— 不按模型名猜能力、不做降级剥图」：plain text message is untouched |
| 16 | `ProviderStreamTimeoutTest` | `test_openai_stream_timeout_is_bounded` | 覆盖「A class whose instances are single test cases」：openai stream timeout is bounded |
| 17 | `ReasoningReplayTest` | `test_appending_a_user_message_keeps_the_wire_prefix` | 覆盖「Both completed and active turns preserve reasoni…」：appending a user message keeps the wire prefix |
| 18 | `ReasoningReplayTest` | `test_completed_text_turn_keeps_reasoning` | 覆盖「Both completed and active turns preserve reasoni…」：completed text turn keeps reasoning |
| 19 | `ReasoningReplayTest` | `test_completed_tool_turn_keeps_reasoning` | 覆盖「Both completed and active turns preserve reasoni…」：completed tool turn keeps reasoning |
| 20 | `ReasoningReplayTest` | `test_original_messages_are_not_mutated` | 覆盖「Both completed and active turns preserve reasoni…」：original messages are not mutated |
| 21 | `ReasoningReplayTest` | `test_routed_deepseek_tools_preserve_full_reasoning` | 覆盖「Both completed and active turns preserve reasoni…」：routed deepseek tools preserve full reasoning |
| 22 | `ReasoningReplayTest` | `test_tool_calls_keep_their_wire_shape` | 覆盖「Both completed and active turns preserve reasoni…」：tool calls keep their wire shape |
| 23 | `ReasoningReplayTest` | `test_tool_message_without_reasoning_gets_an_empty_key` | 没有思维链记录的工具消息也要补空串：缺键与空串在 API 侧不等价。 |
| 24 | `RequestLevelModelTest` | `test_effort_still_reaches_the_wire` | 推理档位照常透传到请求载荷。 |
| 25 | `RequestLevelModelTest` | `test_empty_request_model_falls_back_to_instance_default` | 空串 = 不指定 ⇒ 用实例默认模型，既有调用方行为不变。 |
| 26 | `RequestLevelModelTest` | `test_local_model_check_is_per_requested_model` | 本地模型的判定同理：默认是云端、本次选本地时不能照旧下发推理档位。 |
| 27 | `RequestLevelModelTest` | `test_request_model_wins_over_instance_default` | 覆盖「A class whose instances are single test cases」：request model wins over instance default |
| 28 | `RequestLevelModelTest` | `test_whitespace_is_treated_as_unspecified` | 覆盖「A class whose instances are single test cases」：whitespace is treated as unspecified |
| 29 | `SessionModelSelectionTest` | `test_choice_survives_a_new_process` | 换一个 LiveState 实例（= 换进程）后选择仍在 —— 靠落盘，不靠内存。 |
| 30 | `SessionModelSelectionTest` | `test_empty_clears_the_choice` | 覆盖「会话级模型选择：选中即生效、可读回、跨进程仍在」：empty clears the choice |
| 31 | `SessionModelSelectionTest` | `test_read_only_is_never_used` | 只读会话（`is_read_only` 的 cid）不落盘 —— 同 todo 的白名单纪律。 |
| 32 | `SessionModelSelectionTest` | `test_select_then_read_back` | 覆盖「会话级模型选择：选中即生效、可读回、跨进程仍在」：select then read back |
| 33 | `SessionStateFileTest` | `test_closing_todo_does_not_wipe_the_model` | `close` 只清清单：写盘前必须读回其余分量，否则会覆盖模型。 |
| 34 | `SessionStateFileTest` | `test_every_component_survives_a_new_process` | 覆盖「会话状态文件：模型 / 模式 / 档位 / 清单同住一份，可跨进程读回」：every component survives a new process |
| 35 | `SessionStateFileTest` | `test_file_nests_todo_and_keeps_state_flat` | 覆盖「会话状态文件：模型 / 模式 / 档位 / 清单同住一份，可跨进程读回」：file nests todo and keeps state flat |
| 36 | `SessionStateFileTest` | `test_stale_flat_file_is_ignored` | 只认嵌套结构：平铺把清单字段写在顶层的文件不算会话状态。 |
| 37 | `TurnStartAssemblyTest` | `test_model_module_marks_turn_start` | 覆盖「视觉观测进入工具续跑请求，同时保留两个用户轮的签名」：model module marks turn start |
| 38 | `TurnStartAssemblyTest` | `test_port_default_keeps_everything` | 覆盖「视觉观测进入工具续跑请求，同时保留两个用户轮的签名」：port default keeps everything |
| 39 | `UserFacingTextTest` | `test_500_and_503_name_the_model_server` | 覆盖「用户可见的文案不得混入内部术语」：500 and 503 name the model server |
| 40 | `UserFacingTextTest` | `test_deepseek_official_error_codes_are_mapped` | 与 https://api-docs.deepseek.com/quick_start/error_codes 七码对齐。 |
| 41 | `UserFacingTextTest` | `test_http_hints_are_user_facing_and_history_free` | 覆盖「用户可见的文案不得混入内部术语」：http hints are user facing and history free |

## test_model_retry.py

共 5 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `RemoteDisconnectedRetryTest` | `test_cancel_during_backoff_stops_before_next_attempt` | 覆盖「A class whose instances are single test cases」：cancel during backoff stops before next attempt |
| 2 | `RemoteDisconnectedRetryTest` | `test_does_not_retry_after_a_chunk` | 覆盖「A class whose instances are single test cases」：does not retry after a chunk |
| 3 | `RemoteDisconnectedRetryTest` | `test_other_errors_are_not_retried` | 覆盖「A class whose instances are single test cases」：other errors are not retried |
| 4 | `RemoteDisconnectedRetryTest` | `test_six_disconnects_emit_one_terminal_failure` | 覆盖「A class whose instances are single test cases」：six disconnects emit one terminal failure |
| 5 | `RemoteDisconnectedRetryTest` | `test_succeeds_after_five_retries` | 覆盖「A class whose instances are single test cases」：succeeds after five retries |

## test_model_window.py

共 14 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `CompressionThresholdTest` | `test_bad_percent_uses_70` | 覆盖「A class whose instances are single test cases」：bad percent uses 70 |
| 2 | `CompressionThresholdTest` | `test_missing_window_uses_fallback` | 覆盖「A class whose instances are single test cases」：missing window uses fallback |
| 3 | `CompressionThresholdTest` | `test_window_percent` | 覆盖「A class whose instances are single test cases」：window percent |
| 4 | `EntryWindowTest` | `test_bad_metadata_is_zero_not_an_exception` | 覆盖「A class whose instances are single test cases」：bad metadata is zero not an exception |
| 5 | `EntryWindowTest` | `test_compression_percent_defaults_and_clamps` | 覆盖「A class whose instances are single test cases」：compression percent defaults and clamps |
| 6 | `EntryWindowTest` | `test_entry_exposes_the_window` | 覆盖「A class whose instances are single test cases」：entry exposes the window |
| 7 | `_AppWindowTest` | `test_catalog_entry_window_wins` | 覆盖「A class whose instances are single test cases」：catalog entry window wins |
| 8 | `_AppWindowTest` | `test_compression_percent_comes_from_the_current_model` | 覆盖「A class whose instances are single test cases」：compression percent comes from the current model |
| 9 | `_AppWindowTest` | `test_compression_percent_defaults_to_70` | 覆盖「A class whose instances are single test cases」：compression percent defaults to 70 |
| 10 | `_AppWindowTest` | `test_compression_threshold_falls_back_without_a_window` | 覆盖「A class whose instances are single test cases」：compression threshold falls back without a window |
| 11 | `_AppWindowTest` | `test_compression_threshold_uses_the_model_percent` | 覆盖「A class whose instances are single test cases」：compression threshold uses the model percent |
| 12 | `_AppWindowTest` | `test_context_layout_budget_uses_the_model_threshold` | 覆盖「A class whose instances are single test cases」：context layout budget uses the model threshold |
| 13 | `_AppWindowTest` | `test_entry_without_window_uses_the_shared_default` | 覆盖「A class whose instances are single test cases」：entry without window uses the shared default |
| 14 | `_AppWindowTest` | `test_stale_model_converges_to_the_default_window` | 会话还拿着已删除的模型 id：先收敛回默认，窗口跟着默认走。 |

## test_multi_model_plugin.py

共 31 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `CatalogPayloadTest` | `test_invalid_entries_are_exposed_for_ops` | 覆盖「A class whose instances are single test cases」：invalid entries are exposed for ops |
| 2 | `CatalogPayloadTest` | `test_payload_carries_no_credentials` | 覆盖「A class whose instances are single test cases」：payload carries no credentials |
| 3 | `ParseTest` | `test_anthropic_options_are_ignored_for_openai` | 覆盖「A class whose instances are single test cases」：anthropic options are ignored for openai |
| 4 | `ParseTest` | `test_anthropic_options_are_typed` | 覆盖「A class whose instances are single test cases」：anthropic options are typed |
| 5 | `ParseTest` | `test_bad_context_window_invalidates_the_entry` | 覆盖「A class whose instances are single test cases」：bad context window invalidates the entry |
| 6 | `ParseTest` | `test_bad_default_flag_keeps_entry_non_default` | 覆盖「A class whose instances are single test cases」：bad default flag keeps entry non default |
| 7 | `ParseTest` | `test_bad_entry_does_not_hide_good_ones` | 覆盖「A class whose instances are single test cases」：bad entry does not hide good ones |
| 8 | `ParseTest` | `test_bad_numbers_invalidate_the_entry` | 覆盖「A class whose instances are single test cases」：bad numbers invalidate the entry |
| 9 | `ParseTest` | `test_bad_thinking_flag_invalidates_the_entry` | 覆盖「A class whose instances are single test cases」：bad thinking flag invalidates the entry |
| 10 | `ParseTest` | `test_compression_percent_defaults_to_70` | 覆盖「A class whose instances are single test cases」：compression percent defaults to 70 |
| 11 | `ParseTest` | `test_compression_percent_rejects_out_of_range` | 覆盖「A class whose instances are single test cases」：compression percent rejects out of range |
| 12 | `ParseTest` | `test_context_window_is_carried_as_entry_metadata` | 覆盖「A class whose instances are single test cases」：context window is carried as entry metadata |
| 13 | `ParseTest` | `test_diagnostic_points_at_file_section_and_key` | 覆盖「A class whose instances are single test cases」：diagnostic points at file section and key |
| 14 | `ParseTest` | `test_duplicate_section_is_a_file_level_error` | INI 不允许同名节：重复 id 会让整份文件解析失败，所以只能用不同 id。 |
| 15 | `ParseTest` | `test_malformed_file_is_reported_not_raised` | 覆盖「A class whose instances are single test cases」：malformed file is reported not raised |
| 16 | `ParseTest` | `test_missing_context_window_invalidates_the_entry` | 覆盖「A class whose instances are single test cases」：missing context window invalidates the entry |
| 17 | `ParseTest` | `test_missing_credentials_invalidates_only_that_entry` | 覆盖「A class whose instances are single test cases」：missing credentials invalidates only that entry |
| 18 | `ParseTest` | `test_missing_file_is_empty_not_an_error` | 覆盖「A class whose instances are single test cases」：missing file is empty not an error |
| 19 | `ParseTest` | `test_multiple_defaults_keep_the_first` | 覆盖「A class whose instances are single test cases」：multiple defaults keep the first |
| 20 | `ParseTest` | `test_no_default_marks_the_first_entry` | 覆盖「A class whose instances are single test cases」：no default marks the first entry |
| 21 | `ParseTest` | `test_openai_defaults_and_first_entry_is_default` | 覆盖「A class whose instances are single test cases」：openai defaults and first entry is default |
| 22 | `ParseTest` | `test_placeholder_keys_are_rejected` | 照抄示例留下的占位符不算已配置，插件继续走回落路径。 |
| 23 | `ParseTest` | `test_same_vendor_twice_with_distinct_ids` | 同一家厂商同时走两套协议：id 必须唯一，`provider` 决定各走哪套。 |
| 24 | `ParseTest` | `test_utf8_bom_is_accepted` | 覆盖「A class whose instances are single test cases」：utf8 bom is accepted |
| 25 | `PickerStyleTest` | `test_button_has_no_width_cap` | 覆盖「模型名是唯一辨识依据：下拉与按钮都不许截断它」：button has no width cap |
| 26 | `PickerStyleTest` | `test_menu_grows_with_its_items` | 覆盖「模型名是唯一辨识依据：下拉与按钮都不许截断它」：menu grows with its items |
| 27 | `PickerStyleTest` | `test_names_and_ids_are_not_ellipsized` | 覆盖「模型名是唯一辨识依据：下拉与按钮都不许截断它」：names and ids are not ellipsized |
| 28 | `SlotFactoryTest` | `test_catalog_callback_hot_reads_the_file` | 覆盖「旧 `register` 已删：口径改为「工厂产出的东西 + 片段声明的节点」」：catalog callback hot reads the file |
| 29 | `SlotFactoryTest` | `test_catalog_provider_declared_once` | 目录源重读不会多出一份默认标记。 |
| 30 | `SlotFactoryTest` | `test_factories_produce_catalog_route_and_panel` | 覆盖「旧 `register` 已删：口径改为「工厂产出的东西 + 片段声明的节点」」：factories produce catalog route and panel |
| 31 | `SlotFactoryTest` | `test_fragment_declares_four_own_nodes_and_button` | 覆盖「旧 `register` 已删：口径改为「工厂产出的东西 + 片段声明的节点」」：fragment declares four own nodes and button |

## test_path_registry.py

共 2 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `PathRegistryTest` | `test_registers_path_and_cleans_owner` | 覆盖「A class whose instances are single test cases」：registers path and cleans owner |
| 2 | `PathRegistryTest` | `test_rejects_arbitrary_child_and_kind` | 覆盖「A class whose instances are single test cases」：rejects arbitrary child and kind |

## test_plugin_assembly.py

共 5 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `PluginAssemblyTest` | `test_auto_load_without_assembly_only_adds_manifest` | 覆盖「A class whose instances are single test cases」：auto load without assembly only adds manifest |
| 2 | `PluginAssemblyTest` | `test_auto_loaded_plugin_registers_without_manifest_entry` | 覆盖「A class whose instances are single test cases」：auto loaded plugin registers without manifest entry |
| 3 | `PluginAssemblyTest` | `test_boot_app_loads_auto_plugin_with_empty_manifest` | 覆盖「A class whose instances are single test cases」：boot app loads auto plugin with empty manifest |
| 4 | `PluginAssemblyTest` | `test_manifest_disable_wins` | 覆盖「A class whose instances are single test cases」：manifest disable wins |
| 5 | `PluginAssemblyTest` | `test_retired_assembly_file_does_not_enable_independent_profile` | 覆盖「A class whose instances are single test cases」：retired assembly file does not enable independent profile |

## test_plugin_asset_delivery.py

共 13 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `DisabledPluginTest` | `test_no_assets_registered` | 覆盖「`enabled = 0` 的插件：无节点、无资产、不出现在装载报告里」：no assets registered |
| 2 | `DisabledPluginTest` | `test_no_nodes_declared` | 覆盖「`enabled = 0` 的插件：无节点、无资产、不出现在装载报告里」：no nodes declared |
| 3 | `DisabledPluginTest` | `test_not_reported_as_loaded` | 覆盖「`enabled = 0` 的插件：无节点、无资产、不出现在装载报告里」：not reported as loaded |
| 4 | `SingleDeliveryPathTest` | `test_events_match_event_nodes` | 覆盖「片段节点数与绑定器登记的资产数逐类相等」：events match event nodes |
| 5 | `SingleDeliveryPathTest` | `test_hooks_match_provider_user_message_nodes` | 装配钩子在片段里是 `provider` 且路径带 `prompt/user-messages/`。 |
| 6 | `SingleDeliveryPathTest` | `test_no_plugin_module_defines_register` | 旧注册面已清：插件入口只剩片段，模块里不得再有 `register`。 |
| 7 | `SingleDeliveryPathTest` | `test_prompt_assets_match_provider_nodes` | provider 节点里带 `prompt/` 的：注入源 / 提示词段 / 模式尾部。 |
| 8 | `SingleDeliveryPathTest` | `test_routes_match_route_nodes` | 覆盖「片段节点数与绑定器登记的资产数逐类相等」：routes match route nodes |
| 9 | `SingleDeliveryPathTest` | `test_runtime_is_reachable_by_plugin_name` | 壳层按插件名取到的是装配结果里那个 runtime 节点值（同一对象）。 |
| 10 | `SingleDeliveryPathTest` | `test_settings_match_setting_nodes` | 覆盖「片段节点数与绑定器登记的资产数逐类相等」：settings match setting nodes |
| 11 | `SingleDeliveryPathTest` | `test_single_module_per_plugin` | 同一 plugin.py 只有一份模块对象：不存在 `...plugin` 这种第二份。 |
| 12 | `SingleDeliveryPathTest` | `test_tools_match_tool_nodes` | 覆盖「片段节点数与绑定器登记的资产数逐类相等」：tools match tool nodes |
| 13 | `SingleDeliveryPathTest` | `test_ui_items_match_ui_item_nodes` | 覆盖「片段节点数与绑定器登记的资产数逐类相等」：ui items match ui item nodes |

## test_plugin_contributions.py

共 19 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ContributionRegistryTest` | `test_drop_plugin_removes_routes` | 覆盖「A class whose instances are single test cases」：drop plugin removes routes |
| 2 | `ContributionRegistryTest` | `test_route_duplicate_rejected` | 覆盖「A class whose instances are single test cases」：route duplicate rejected |
| 3 | `ContributionRegistryTest` | `test_route_exact_match` | 覆盖「A class whose instances are single test cases」：route exact match |
| 4 | `ContributionRegistryTest` | `test_route_exact_wins_over_parameter` | 同时声明 `tasks` 与 `tasks/:sid` 时，`tasks` 不能被参数路由抢走。 |
| 5 | `ContributionRegistryTest` | `test_route_methods_supported` | 覆盖「A class whose instances are single test cases」：route methods supported |
| 6 | `ContributionRegistryTest` | `test_route_multi_segment_parameter` | 覆盖「A class whose instances are single test cases」：route multi segment parameter |
| 7 | `ContributionRegistryTest` | `test_route_namespace_is_per_plugin` | 端点路径自带插件命名空间，两个插件同名端点互不覆盖。 |
| 8 | `ContributionRegistryTest` | `test_route_path_parameter` | 覆盖「A class whose instances are single test cases」：route path parameter |
| 9 | `ContributionRegistryTest` | `test_route_rejects_bad_parameter_name` | 覆盖「A class whose instances are single test cases」：route rejects bad parameter name |
| 10 | `ContributionRegistryTest` | `test_route_rejects_bad_paths` | 覆盖「A class whose instances are single test cases」：route rejects bad paths |
| 11 | `ContributionRegistryTest` | `test_route_rejects_bad_plugin_and_method` | 覆盖「A class whose instances are single test cases」：route rejects bad plugin and method |
| 12 | `ContributionRegistryTest` | `test_route_segment_count_must_match` | 覆盖「A class whose instances are single test cases」：route segment count must match |
| 13 | `ContributionWiringTest` | `test_add_context_source_returns_disposer` | 覆盖「上下文注入源与插件数据目录的接线（直连底层，不经已移除的注册面）」：add context source returns disposer |
| 14 | `ContributionWiringTest` | `test_data_dir_is_per_plugin_and_created` | 覆盖「上下文注入源与插件数据目录的接线（直连底层，不经已移除的注册面）」：data dir is per plugin and created |
| 15 | `ContributionWiringTest` | `test_data_dir_none_without_host_root` | 覆盖「上下文注入源与插件数据目录的接线（直连底层，不经已移除的注册面）」：data dir none without host root |
| 16 | `ContributionWiringTest` | `test_data_dir_path_is_absolute` | 覆盖「上下文注入源与插件数据目录的接线（直连底层，不经已移除的注册面）」：data dir path is absolute |
| 17 | `ContributionWiringTest` | `test_data_dir_sanitizes_plugin_name` | 覆盖「上下文注入源与插件数据目录的接线（直连底层，不经已移除的注册面）」：data dir sanitizes plugin name |
| 18 | `ExternalPluginRootAssetTest` | `test_plugin_asset_uses_tracked_root` | 覆盖「外部 path= 插件：资产根走 plugin_root，而不是 plugins_dir/<na…」：plugin asset uses tracked root |
| 19 | `PluginAssetUrlTest` | `test_asset_rel_parsing` | 覆盖「面板脚本资产路径的解析（壳层按它取文件）」：asset rel parsing |

## test_plugin_disable_cascade.py

共 6 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `DependentsTest` | `test_leaf_plugin_has_no_dependents` | 覆盖「A class whose instances are single test cases」：leaf plugin has no dependents |
| 2 | `DependentsTest` | `test_tts_is_required_by_ai_cosplay` | 覆盖「A class whose instances are single test cases」：tts is required by ai cosplay |
| 3 | `DependentsTest` | `test_unknown_plugin_has_no_dependents` | 覆盖「A class whose instances are single test cases」：unknown plugin has no dependents |
| 4 | `DisableCascadeTest` | `test_disabling_leaf_keeps_tts_untouched` | 覆盖「A class whose instances are single test cases」：disabling leaf keeps tts untouched |
| 5 | `DisableCascadeTest` | `test_disabling_tts_also_disables_ai_cosplay` | 覆盖「A class whose instances are single test cases」：disabling tts also disables ai cosplay |
| 6 | `DisableCascadeTest` | `test_enable_has_no_cascade` | 覆盖「A class whose instances are single test cases」：enable has no cascade |

## test_plugin_editor.py

共 4 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `UndeclaredKeyTest` | `test_group_save_ignores_legacy_key` | 覆盖「A class whose instances are single test cases」：group save ignores legacy key |
| 2 | `UndeclaredKeyTest` | `test_legacy_key_is_not_written_back_from_form` | 覆盖「A class whose instances are single test cases」：legacy key is not written back from form |
| 3 | `UndeclaredKeyTest` | `test_legacy_key_stays_in_file` | 覆盖「A class whose instances are single test cases」：legacy key stays in file |
| 4 | `UndeclaredKeyTest` | `test_save_keeps_going_when_config_has_legacy_key` | 覆盖「A class whose instances are single test cases」：save keeps going when config has legacy key |

## test_plugin_events.py

共 3 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `PluginEventHotplugTest` | `test_cross_plugin_delivery_reload_rollback_and_disable` | 覆盖「A class whose instances are single test cases」：cross plugin delivery reload rollback and disable |
| 2 | `PluginEventValidationTest` | `test_declared_channel_and_reference_are_valid` | 覆盖「A class whose instances are single test cases」：declared channel and reference are valid |
| 3 | `PluginEventValidationTest` | `test_invalid_channel_and_subscription_are_rejected` | 覆盖「A class whose instances are single test cases」：invalid channel and subscription are rejected |

## test_plugin_factory_origin.py

共 8 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `InjectionRequiredTest` | `test_injected_is_not_the_stub` | 覆盖「未注入插件解析器时必须报错且指明要注入，不许静默回退」：injected is not the stub |
| 2 | `InjectionRequiredTest` | `test_uninjected_raises_with_guidance` | 覆盖「未注入插件解析器时必须报错且指明要注入，不许静默回退」：uninjected raises with guidance |
| 3 | `ModuleIdentityTest` | `test_loader_then_resolver_yields_one_object` | 先走装载器、再走工厂解析：入口模块只有一个且 is 相同。 |
| 4 | `ModuleIdentityTest` | `test_repeated_resolution_does_not_reexec` | 重复解析不会重新执行 plugin.py（重新执行就等于第二份模块）。 |
| 5 | `ModuleIdentityTest` | `test_resolver_then_loader_yields_one_object` | 反过来也一样：解析先到，装载器复用同一对象。 |
| 6 | `ModuleIdentityTest` | `test_submodule_lives_under_the_same_package` | 子模块是 <入口包>.<段>，不再套一层 .plugin。 |
| 7 | `PackageNameOwnershipTest` | `test_capabilities_owns_the_prefix` | 覆盖「包名字面量只许出现在 capabilities，core 不得自带」：capabilities owns the prefix |
| 8 | `PackageNameOwnershipTest` | `test_core_has_no_plugin_package_literal` | 覆盖「包名字面量只许出现在 capabilities，core 不得自带」：core has no plugin package literal |

## test_plugin_hotplug.py

共 16 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `PluginHotplugTest` | `test_bad_factory_keeps_previous_generation` | 覆盖「A class whose instances are single test cases」：bad factory keeps previous generation |
| 2 | `PluginHotplugTest` | `test_binding_failure_restores_previous_generation` | 覆盖「A class whose instances are single test cases」：binding failure restores previous generation |
| 3 | `PluginHotplugTest` | `test_changes_wait_for_all_active_turns` | 覆盖「A class whose instances are single test cases」：changes wait for all active turns |
| 4 | `PluginHotplugTest` | `test_deferred_config_failure_is_queryable_and_preserves_saved_text` | 覆盖「A class whose instances are single test cases」：deferred config failure is queryable and preserves saved text |
| 5 | `PluginHotplugTest` | `test_disable_and_enable_restores_tool` | 覆盖「A class whose instances are single test cases」：disable and enable restores tool |
| 6 | `PluginHotplugTest` | `test_disabled_manifest_prevents_initial_construction` | 覆盖「A class whose instances are single test cases」：disabled manifest prevents initial construction |
| 7 | `PluginHotplugTest` | `test_external_factory_is_rejected_when_tree_policy_is_required` | 覆盖「A class whose instances are single test cases」：external factory is rejected when tree policy is required |
| 8 | `PluginHotplugTest` | `test_external_manifest_path_controls_fragment_and_factory` | 覆盖「A class whose instances are single test cases」：external manifest path controls fragment and factory |
| 9 | `PluginHotplugTest` | `test_last_queued_request_wins` | 覆盖「A class whose instances are single test cases」：last queued request wins |
| 10 | `PluginHotplugTest` | `test_operation_history_is_bounded_readonly_and_has_terminal_states` | 覆盖「A class whose instances are single test cases」：operation history is bounded readonly and has terminal states |
| 11 | `PluginHotplugTest` | `test_parallel_turn_keeps_old_tool_until_reader_exits` | 覆盖「A class whose instances are single test cases」：parallel turn keeps old tool until reader exits |
| 12 | `PluginHotplugTest` | `test_plugin_directory_removal_retracts_its_capabilities` | 覆盖「A class whose instances are single test cases」：plugin directory removal retracts its capabilities |
| 13 | `PluginHotplugTest` | `test_pure_declarative_plugin_can_be_enabled` | 覆盖「A class whose instances are single test cases」：pure declarative plugin can be enabled |
| 14 | `PluginHotplugTest` | `test_reload_reads_changed_source_without_restart` | 覆盖「A class whose instances are single test cases」：reload reads changed source without restart |
| 15 | `PluginHotplugTest` | `test_snapshot_structure_rejects_mutation` | 覆盖「A class whose instances are single test cases」：snapshot structure rejects mutation |
| 16 | `WebUIHotplugTest` | `test_ui_without_python_entry_can_be_reenabled` | 覆盖「A class whose instances are single test cases」：ui without python entry can be reenabled |

## test_plugin_http.py

共 17 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `PluginHttpTest` | `test_404_lists_available_endpoints` | 覆盖「真服务 + 夹具插件；整类共用一个实例」：404 lists available endpoints |
| 2 | `PluginHttpTest` | `test_asset_rejects_escape` | 覆盖「真服务 + 夹具插件；整类共用一个实例」：asset rejects escape |
| 3 | `PluginHttpTest` | `test_asset_rejects_non_whitelisted_type` | 覆盖「真服务 + 夹具插件；整类共用一个实例」：asset rejects non whitelisted type |
| 4 | `PluginHttpTest` | `test_asset_served_as_javascript` | 覆盖「真服务 + 夹具插件；整类共用一个实例」：asset served as javascript |
| 5 | `PluginHttpTest` | `test_checked_files_reach_the_context` | 经插件的勾选端点写进去的文件，必须真的变成注入上下文的系统消息。 |
| 6 | `PluginHttpTest` | `test_delete_removes` | 覆盖「真服务 + 夹具插件；整类共用一个实例」：delete removes |
| 7 | `PluginHttpTest` | `test_get_list_and_path_parameter` | 覆盖「真服务 + 夹具插件；整类共用一个实例」：get list and path parameter |
| 8 | `PluginHttpTest` | `test_handler_exception_does_not_kill_shell` | 插件端点抛错应变成 500，而不是打挂服务。 |
| 9 | `PluginHttpTest` | `test_panel_script_served_as_javascript` | 覆盖「真服务 + 夹具插件；整类共用一个实例」：panel script served as javascript |
| 10 | `PluginHttpTest` | `test_panel_style_served_as_css` | 插件的样式表由插件自己提供、按面板声明送达。 |
| 11 | `PluginHttpTest` | `test_parameter_route_does_not_capture_wrong_method` | 覆盖「真服务 + 夹具插件；整类共用一个实例」：parameter route does not capture wrong method |
| 12 | `PluginHttpTest` | `test_plugin_panel_logic_lives_in_the_plugin` | 面板的脚本与样式都在插件目录里，壳层不掺和插件面板的渲染。 |
| 13 | `PluginHttpTest` | `test_plugin_style_source_declares_its_own_classes` | 样式确实在插件里：插件目录下有自己的样式表。 |
| 14 | `PluginHttpTest` | `test_post_creates_and_receives_body_and_query` | 覆盖「真服务 + 夹具插件；整类共用一个实例」：post creates and receives body and query |
| 15 | `PluginHttpTest` | `test_put_updates_via_path_parameter` | 覆盖「真服务 + 夹具插件；整类共用一个实例」：put updates via path parameter |
| 16 | `PluginHttpTest` | `test_shell_public_stylesheet_does_not_carry_plugin_styles` | 壳层的公共样式表里不该出现插件专属的样式规则。 |
| 17 | `PluginHttpTest` | `test_unknown_path_and_plugin_are_404` | 覆盖「真服务 + 夹具插件；整类共用一个实例」：unknown path and plugin are 404 |

## test_plugin_slot_factories.py

共 5 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `DependencyOrderTest` | `test_no_cycle` | 覆盖「新增的依赖边必须成环可检，且方向正确」：no cycle |
| 2 | `DependencyOrderTest` | `test_services_precede_their_consumers` | 覆盖「新增的依赖边必须成环可检，且方向正确」：services precede their consumers |
| 3 | `DependencyOrderTest` | `test_three_services_are_before_plugin_runtimes` | 覆盖「新增的依赖边必须成环可检，且方向正确」：three services are before plugin runtimes |
| 4 | `PluginFactoryConstructTest` | `test_every_plugin_factory_constructs` | 覆盖「合并结果里每个插件 factory 节点都能用最小 BuildContext 构造」：every plugin factory constructs |
| 5 | `PluginFactoryConstructTest` | `test_plugin_node_count_by_kind` | 按 kind 分组报数：装配不再跳过后，这些节点必须全都有值。 |

## test_plugin_ui_files.py

共 2 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `PluginUiFileTest` | `test_every_plugin_has_one_ui_fragment` | 覆盖「A class whose instances are single test cases」：every plugin has one ui fragment |
| 2 | `PluginUiFileTest` | `test_no_stale_ui_filenames` | 覆盖「A class whose instances are single test cases」：no stale ui filenames |

## test_plugins.py

共 24 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `AppWiringTest` | `test_build_app_empty_whitelist_noop` | 覆盖「A class whose instances are single test cases」：build app empty whitelist noop |
| 2 | `AppWiringTest` | `test_build_app_loads_whitelisted_plugin` | 插件工具由片段声明，build_app 装配后就应在注册表里。 |
| 3 | `ConfigParseTest` | `test_get_plugins_parse` | 清单解析只做解析：`[plugin:<名字>]` 节，节里没有字段也合法。 |
| 4 | `ConfigParseTest` | `test_load_logs_source_integrity` | 装载时 stderr 须留下入口文件来源与完整性摘要。 |
| 5 | `ConfigParseTest` | `test_load_manifest_resolves_paths_and_reports_errors` | 装载方把 `path` 落到自己的插件根，并把配置错误变成报告。 |
| 6 | `ConfigParseTest` | `test_profile_overlay_overrides_named_fields` | profile 只覆盖显式字段，未声明项继承基底。 |
| 7 | `ConfigParseTest` | `test_tree_only_rejects_external_path` | plugin_tree_only 打开时，清单里的树外 path 不得装载。 |
| 8 | `PluginHostTest` | `test_broken_import_isolated` | 单个插件导入失败不连坐其余插件：报错归它自己，其他照常装载。 |
| 9 | `PluginHostTest` | `test_discover_filters` | 覆盖「加载器行为（临时目录造插件）」：discover filters |
| 10 | `PluginHostTest` | `test_discover_missing_dir` | 覆盖「加载器行为（临时目录造插件）」：discover missing dir |
| 11 | `PluginHostTest` | `test_load_enabled_filters_by_whitelist` | 白名单只决定哪些插件模块被装载；插件资产不归装载器交付。 |
| 12 | `PluginHostTest` | `test_missing_register_still_loads` | 装载器只把模块准备好，不要求 plugin.py 定义 `register`。 |
| 13 | `PluginHostTest` | `test_module_namespace_and_unload` | 覆盖「加载器行为（临时目录造插件）」：module namespace and unload |
| 14 | `PluginHostTest` | `test_plugin_tool_runs_via_pipeline` | 插件声明的工具装进注册表后能被管线执行。 |
| 15 | `PluginHostTest` | `test_register_is_not_executed` | `register` 不再被装载器执行：它抛错也不影响装载。 |
| 16 | `PluginHostTest` | `test_relative_submodule_import` | 覆盖「加载器行为（临时目录造插件）」：relative submodule import |
| 17 | `PluginHostTest` | `test_reload_skips_loaded` | 覆盖「加载器行为（临时目录造插件）」：reload skips loaded |
| 18 | `PluginHostTest` | `test_reports_accumulate` | 覆盖「加载器行为（临时目录造插件）」：reports accumulate |
| 19 | `PluginHostTest` | `test_unknown_name_reports_error` | 覆盖「加载器行为（临时目录造插件）」：unknown name reports error |
| 20 | `PluginHostTest` | `test_unload_all_idempotent` | 覆盖「加载器行为（临时目录造插件）」：unload all idempotent |
| 21 | `PluginIdentityFallbackTest` | `test_identity_ignores_plugin_config` | 覆盖「插件身份只来自 `plugin-meta.json`：列表里所有插件走同一条规则」：identity ignores plugin config |
| 22 | `PluginIdentityFallbackTest` | `test_list_plugins_shows_declared_name_without_a_config` | 卡片标题取 `name` 而不是目录名 —— 不能只有配过的插件才显示中文名。 |
| 23 | `PluginIdentityFallbackTest` | `test_meta_supplies_identity_when_config_is_absent` | 覆盖「插件身份只来自 `plugin-meta.json`：列表里所有插件走同一条规则」：meta supplies identity when config is absent |
| 24 | `PluginIdentityFallbackTest` | `test_no_files_falls_back_to_folder_name` | 覆盖「插件身份只来自 `plugin-meta.json`：列表里所有插件走同一条规则」：no files falls back to folder name |

## test_port_cleanup.py

共 4 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `PortCleanupTest` | `test_force_stop_stops_when_kill_fails` | 覆盖「A class whose instances are single test cases」：force stop stops when kill fails |
| 2 | `PortCleanupTest` | `test_force_stop_waits_for_release` | 覆盖「A class whose instances are single test cases」：force stop waits for release |
| 3 | `PortCleanupTest` | `test_kill_pid_uses_windows_tree_kill` | 覆盖「A class whose instances are single test cases」：kill pid uses windows tree kill |
| 4 | `PortCleanupTest` | `test_windows_listener_filter_uses_local_host` | 覆盖「A class whose instances are single test cases」：windows listener filter uses local host |

## test_present_tool.py

共 2 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `PresentToolTest` | `test_rejects_missing_and_empty_lists` | 覆盖「A class whose instances are single test cases」：rejects missing and empty lists |
| 2 | `PresentToolTest` | `test_returns_metadata_without_reading_content` | 覆盖「A class whose instances are single test cases」：returns metadata without reading content |

## test_process_guard.py

共 3 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `AdoptTest` | `test_adopted_child_dies_with_parent` | 父进程退出后子进程必须消失——这条是守护的实质，不能只测返回值。 |
| 2 | `AdoptTest` | `test_rejects_invalid_pid` | 覆盖「A class whose instances are single test cases」：rejects invalid pid |
| 3 | `AdoptTest` | `test_returns_bool_for_real_child` | 真起一个子进程交给作业对象；不断言必然成功——父进程若已在别的 作业对象里，嵌套可能被拒，那属于环境限制，不该让本用例变红。 |

## test_prompt_artifact_section.py

共 4 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ArtifactSectionTest` | `test_every_mode_keeps_section` | 模式段替换不得吞掉交付物章节。 |
| 2 | `ArtifactSectionTest` | `test_section_carries_output_mechanics` | 内联语法、绝对路径、回看与临时目录这四条是章节的实际内容。 |
| 3 | `ArtifactSectionTest` | `test_section_names_only_builtin_tools` | 插件工具不写进基础提示词：卸载后提示词不能指向不存在的工具。 |
| 4 | `ArtifactSectionTest` | `test_section_sits_between_coding_and_terminology` | 段序固定，术语表必须在它之后——否则「确认」两义会先入为主。 |

## test_prompt_sections.py

共 2 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `PromptSectionsTest` | `test_extra_sections_sit_inside_the_system_prompt` | 覆盖「同名章节合并与系统提示词注入位置」：extra sections sit inside the system prompt |
| 2 | `PromptSectionsTest` | `test_same_heading_is_merged_once` | 覆盖「同名章节合并与系统提示词注入位置」：same heading is merged once |

## test_prompt_slot.py

共 1 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `PromptSlotTest` | `test_replace_prompt_assembly` | 覆盖「A class whose instances are single test cases」：replace prompt assembly |

## test_prompt_tail.py

共 5 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `PromptTailTest` | `test_empty_source_does_not_add_separator` | 覆盖「A class whose instances are single test cases」：empty source does not add separator |
| 2 | `PromptTailTest` | `test_failing_source_does_not_block_other_sources` | 覆盖「A class whose instances are single test cases」：failing source does not block other sources |
| 3 | `PromptTailTest` | `test_non_callable_source_is_rejected` | 覆盖「A class whose instances are single test cases」：non callable source is rejected |
| 4 | `PromptTailTest` | `test_renders_in_registration_order_and_disposes_idempotently` | 覆盖「A class whose instances are single test cases」：renders in registration order and disposes idempotently |
| 5 | `PromptTailTest` | `test_subagent_hidden_source_is_not_rendered` | 覆盖「A class whose instances are single test cases」：subagent hidden source is not rendered |

## test_protocol_contract.py

共 13 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `AssetReusePolicyTest` | `test_media_and_markdown_rendering_is_frontend_side` | 后端载荷不含 HTML——工具结果与事件均为结构化数据。 |
| 2 | `AssetReusePolicyTest` | `test_media_embedding_uses_markdown_syntax` | 媒体以 Markdown 图片语法嵌入，非 base64 / HTML。 |
| 3 | `EventVocabularyTest` | `test_frontend_consumed_set_is_fully_mapped` | 映射表覆盖 FRONTEND_CONSUMED，无悬空类型。 |
| 4 | `EventVocabularyTest` | `test_ignored_source_types_are_explicitly_dropped` | 覆盖「词汇表与映射完整性」：ignored source types are explicitly dropped |
| 5 | `EventVocabularyTest` | `test_no_source_type_mapped_to_unknown_new_event` | 覆盖「词汇表与映射完整性」：no source type mapped to unknown new event |
| 6 | `KernelEventEmissionTest` | `test_core_structural_events_emitted` | 覆盖「内核真实产出的事件序列满足前端契约」：core structural events emitted |
| 7 | `KernelEventEmissionTest` | `test_event_envelope_is_type_plus_data` | 载荷为统一信封（type + data），前端 JSON.parse 后按 type 分派。 |
| 8 | `KernelEventEmissionTest` | `test_every_event_carries_conversation_id` | 单流多路复用依赖每个事件绑定 conversation_id。 |
| 9 | `KernelEventEmissionTest` | `test_tool_and_message_events_emitted` | 覆盖「内核真实产出的事件序列满足前端契约」：tool and message events emitted |
| 10 | `SessionIsolationContractTest` | `test_confirm_id_is_session_scoped` | 确认端点须按 cid 解析门控，不得落默认桶。 |
| 11 | `SessionIsolationContractTest` | `test_events_of_two_sessions_carry_distinct_cids` | 覆盖「多会话隔离与门控确认按 cid 解析（前端分派契约的后端前提）」：events of two sessions carry distinct cids |
| 12 | `UiStateContractTest` | `test_transient_ui_state_is_per_session` | 模式 / 折叠态归 live_state（按 cid），不落全局单例。 |
| 13 | `UiStateContractTest` | `test_usage_and_reasoning_are_provider_side` | 用量经 usage 事件；推理档位属 provider 请求参数。 |

## test_provider_meta.py

共 8 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `DeriveMessagesMetaTest` | `test_old_logs_without_the_key_still_derive` | 覆盖「A class whose instances are single test cases」：old logs without the key still derive |
| 2 | `DeriveMessagesMetaTest` | `test_provider_meta_survives_replay` | 覆盖「A class whose instances are single test cases」：provider meta survives replay |
| 3 | `DeriveMessagesMetaTest` | `test_unknown_subkeys_are_carried_not_validated` | 覆盖「A class whose instances are single test cases」：unknown subkeys are carried not validated |
| 4 | `LlmEventModelTest` | `test_done_reports_request_model` | 覆盖「模型生命周期事件必须报告本次请求的模型，而不是 provider 默认值」：done reports request model |
| 5 | `ModelMessageMetaTest` | `test_later_meta_wins_on_shared_keys` | 覆盖「A class whose instances are single test cases」：later meta wins on shared keys |
| 6 | `ModelMessageMetaTest` | `test_meta_delta_is_collected_verbatim` | 覆盖「A class whose instances are single test cases」：meta delta is collected verbatim |
| 7 | `ModelMessageMetaTest` | `test_no_meta_delta_leaves_the_key_absent` | 覆盖「A class whose instances are single test cases」：no meta delta leaves the key absent |
| 8 | `OpenAiWireNeverSeesMetaTest` | `test_wire_messages_strip_provider_meta` | 覆盖「A class whose instances are single test cases」：wire messages strip provider meta |

## test_provider_router.py

共 14 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `RoutedStreamTest` | `test_allowed_models_is_an_immutable_record` | 覆盖「A class whose instances are single test cases」：allowed models is an immutable record |
| 2 | `RoutedStreamTest` | `test_catalog_id_is_rewritten_to_the_provider_model_name` | 覆盖「A class whose instances are single test cases」：catalog id is rewritten to the provider model name |
| 3 | `RoutedStreamTest` | `test_empty_model_falls_back_to_default_id_resolution` | 覆盖「A class whose instances are single test cases」：empty model falls back to default id resolution |
| 4 | `RoutedStreamTest` | `test_fallback_applies_only_to_allowed_ids` | 覆盖「A class whose instances are single test cases」：fallback applies only to allowed ids |
| 5 | `RoutedStreamTest` | `test_fallback_is_off_by_default` | 覆盖「A class whose instances are single test cases」：fallback is off by default |
| 6 | `RoutedStreamTest` | `test_model_property_prefers_default_id` | 覆盖「A class whose instances are single test cases」：model property prefers default id |
| 7 | `RoutedStreamTest` | `test_provider_without_model_name_gets_the_request_unchanged` | 覆盖「A class whose instances are single test cases」：provider without model name gets the request unchanged |
| 8 | `RoutedStreamTest` | `test_reload_default_is_visible_through_default_provider` | 覆盖「A class whose instances are single test cases」：reload default is visible through default provider |
| 9 | `RoutedStreamTest` | `test_reload_default_takes_effect_on_the_next_request` | 覆盖「A class whose instances are single test cases」：reload default takes effect on the next request |
| 10 | `RoutedStreamTest` | `test_reload_policy_can_disable_fallback` | 覆盖「A class whose instances are single test cases」：reload policy can disable fallback |
| 11 | `RoutedStreamTest` | `test_reload_policy_updates_model_and_allowed_models` | 覆盖「A class whose instances are single test cases」：reload policy updates model and allowed models |
| 12 | `RoutedStreamTest` | `test_router_without_default_id_uses_default_instance` | 覆盖「A class whose instances are single test cases」：router without default id uses default instance |
| 13 | `RoutedStreamTest` | `test_routes_to_the_requested_model` | 覆盖「A class whose instances are single test cases」：routes to the requested model |
| 14 | `RoutedStreamTest` | `test_unknown_model_raises_instead_of_silently_using_default` | 覆盖「A class whose instances are single test cases」：unknown model raises instead of silently using default |

## test_quality_pipeline.py

共 19 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `QualityPipelineTest` | `test_apply_patch_channel` | apply_patch：写之前解锁的另一份仍可提交；同一路径写之后才解锁的要先 review。 |
| 2 | `QualityPipelineTest` | `test_assistant_claim_fixed` | 无证据声称"已修复"会被拦下。 |
| 3 | `QualityPipelineTest` | `test_intent_evidence_gate` | debug 意图下无证据拒写；采证后放行。 |
| 4 | `QualityPipelineTest` | `test_intent_switch_resets_evidence` | 切换意图重置证据状态。 |
| 5 | `QualityPipelineTest` | `test_large_delete_flag` | 大删除检测置红灯。 |
| 6 | `QualityPipelineTest` | `test_large_diff_limit_is_120_lines` | 替换内容恰好 120 行放行，121 行拒绝。 |
| 7 | `QualityPipelineTest` | `test_path_format_equivalent` | 反斜杠/正斜杠路径等价。 |
| 8 | `QualityPipelineTest` | `test_path_required` | 空路径被拒。 |
| 9 | `QualityPipelineTest` | `test_post_write_checks_json` | JSON 文件本地检查。 |
| 10 | `QualityPipelineTest` | `test_post_write_checks_py` | Python 文件本地检查：坏→红灯，修复→转绿。 |
| 11 | `QualityPipelineTest` | `test_replace_target_span_limit_is_independent` | 目标区间恰好 120 行放行，121 行拒绝，不能由短替换内容绕过。 |
| 12 | `QualityPipelineTest` | `test_report_structure` | 质量报告结构。 |
| 13 | `QualityPipelineTest` | `test_review_clears_large_delete_not_diag` | 大删除因 review 解除；诊断红灯不解除。 |
| 14 | `RereadAnchorTest` | `test_anchor_follows_file_not_stale_number` | 文件前面插入一行后，同一个 old_text 的锚点行号跟着变。 |
| 15 | `RereadAnchorTest` | `test_anchor_for_whole_file_write` | 整体覆盖类：给当前行数与字节数，供对照自己预期覆盖的内容。 |
| 16 | `RereadAnchorTest` | `test_anchor_reports_missing_old_text` | old_text 已被上次写入改掉：如实说找不到，不给假行号。 |
| 17 | `RereadAnchorTest` | `test_anchor_reports_stale_line_range` | 行区间超出当前文件：直接说行号过期。 |
| 18 | `RereadAnchorTest` | `test_anchor_when_file_missing` | 目标文件读不到：如实说明，不编造锚点。 |
| 19 | `RereadAnchorTest` | `test_literal_anchor_shows_current_line` | 字面替换：给出 old_text 在当前文件里的行号与那一行内容。 |

## test_queue_runner.py

共 11 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `InsertDeliveryTest` | `test_busy_insert_is_deduplicated_and_keeps_queue_order` | 覆盖「A class whose instances are single test cases」：busy insert is deduplicated and keeps queue order |
| 2 | `InsertDeliveryTest` | `test_failed_batch_claim_keeps_items_visible_and_retryable` | 覆盖「A class whose instances are single test cases」：failed batch claim keeps items visible and retryable |
| 3 | `InsertDeliveryTest` | `test_idle_insert_starts_one_queue_driven_run` | 覆盖「A class whose instances are single test cases」：idle insert starts one queue driven run |
| 4 | `InsertDeliveryTest` | `test_late_insert_is_consumed_by_finishing_runner` | 覆盖「A class whose instances are single test cases」：late insert is consumed by finishing runner |
| 5 | `InsertDeliveryTest` | `test_nested_meta_cannot_override_message_fields` | 覆盖「A class whose instances are single test cases」：nested meta cannot override message fields |
| 6 | `InsertDeliveryTest` | `test_stop_holds_queue_until_explicit_send` | 覆盖「A class whose instances are single test cases」：stop holds queue until explicit send |
| 7 | `PausedQueueTest` | `test_host_paused_flag_keeps_queue` | 覆盖「A class whose instances are single test cases」：host paused flag keeps queue |
| 8 | `PausedQueueTest` | `test_insertion_keeps_busy_start_but_next_queued_round_resets_it` | 覆盖「A class whose instances are single test cases」：insertion keeps busy start but next queued round resets it |
| 9 | `PausedQueueTest` | `test_new_input_cancels_pending_confirm` | All input sources settle the suspension before recording the new input. |
| 10 | `PausedQueueTest` | `test_paused_turn_keeps_queue` | 覆盖「A class whose instances are single test cases」：paused turn keeps queue |
| 11 | `PausedQueueTest` | `test_round_end_settles_confirmation_only_when_not_paused` | 覆盖「A class whose instances are single test cases」：round end settles confirmation only when not paused |

## test_queued_input.py

共 4 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `QueuedInputModuleTest` | `test_batch_contains_system_agent_and_user_inserts_only` | 覆盖「A class whose instances are single test cases」：batch contains system agent and user inserts only |
| 2 | `QueuedInputModuleTest` | `test_batch_emits_each_input_as_a_separate_fact` | 覆盖「A class whose instances are single test cases」：batch emits each input as a separate fact |
| 3 | `QueuedInputModuleTest` | `test_claims_one_insert_item_and_emits_input_fact` | 覆盖「A class whose instances are single test cases」：claims one insert item and emits input fact |
| 4 | `QueuedInputModuleTest` | `test_no_insert_item_is_noop` | 覆盖「A class whose instances are single test cases」：no insert item is noop |

## test_readonly_tools.py

共 33 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `GlobFilesToolTest` | `test_derived_dirs_skipped_and_reported` | 默认剪 .git / __pycache__；回执报数；include_derived 可显式放开。 |
| 2 | `GlobFilesToolTest` | `test_entry_type_dir` | 目录过滤。 |
| 3 | `GlobFilesToolTest` | `test_invalid_entry_type_raises` | 非法 entry_type 抛 ValueError。 |
| 4 | `GlobFilesToolTest` | `test_limit_truncation` | limit 截断并标记。 |
| 5 | `GlobFilesToolTest` | `test_non_recursive` | 非递归仅当前层。 |
| 6 | `GlobFilesToolTest` | `test_path_not_dir_raises` | path 指向文件而非目录时抛 ValueError。 |
| 7 | `GlobFilesToolTest` | `test_recursive_default` | 默认递归；**/ 前缀剥除。 |
| 8 | `GrepFilesToolTest` | `test_binary_file_skipped` | 含 NUL 字节的文件被跳过（二进制嗅探）。 |
| 9 | `GrepFilesToolTest` | `test_blank_pattern_says_what_to_fix` | 字面模式 \| 分隔后无有效段：只说 pattern 与 regex 两个真正相关的处置。 |
| 10 | `GrepFilesToolTest` | `test_limit_truncation` | limit 截断并标记。 |
| 11 | `GrepFilesToolTest` | `test_literal_hits` | 字面命中（含子目录；相对路径输出）。 |
| 12 | `GrepFilesToolTest` | `test_missing_path_is_not_reported_as_wrong_type` | 路径不存在与类型不对必须分开说：两者处置完全不同。 |
| 13 | `GrepFilesToolTest` | `test_missing_pattern_raises` | 缺少 pattern 抛 ValueError。 |
| 14 | `GrepFilesToolTest` | `test_no_match` | 无命中：空结果不截断。 |
| 15 | `GrepFilesToolTest` | `test_or_separator` | 字面模式 \| 为 OR 分隔。 |
| 16 | `GrepFilesToolTest` | `test_path_not_dir_raises` | path 指向文件：说清本工具只搜目录，并给出真能吃下单文件的工具。 |
| 17 | `GrepFilesToolTest` | `test_regex_and_ignore_case` | 正则 + 忽略大小写（三个文件行首均命中：alpha / Alpha / alpha deep）。 |
| 18 | `ReadFileToolTest` | `test_empty_file` | 空文件：返回空内容与 0 行，不报错。 |
| 19 | `ReadFileToolTest` | `test_invalid_range_raises` | start 超出总行数时抛 ValueError。 |
| 20 | `ReadFileToolTest` | `test_max_chars_truncation` | max_chars 截断并标记。 |
| 21 | `ReadFileToolTest` | `test_missing_file_raises` | 文件不存在抛 FileNotFoundError（管道回灌）。 |
| 22 | `ReadFileToolTest` | `test_missing_path_raises` | 缺少 path 抛 ValueError。 |
| 23 | `ReadFileToolTest` | `test_range_clamped_to_end` | line_end 超界时 clamp 到文件尾。 |
| 24 | `ReadFileToolTest` | `test_read_full_text` | 全文读取。 |
| 25 | `ReadFileToolTest` | `test_read_line_range` | 行区间切片（1-based 闭区间）。 |
| 26 | `RegistryPipelineIntegrationTest` | `test_register_and_execute_via_pipeline` | 三工具注册进 ToolRegistry；经 ToolPipeline.execute 驱动 read_file。 |
| 27 | `RegistryPipelineIntegrationTest` | `test_tool_error_structured` | 工具异常：管道捕获为 ok=False 回灌。 |
| 28 | `RegistryPipelineIntegrationTest` | `test_unknown_tool_via_pipeline` | 未注册工具名：管道结构化回灌（不抛异常）。 |
| 29 | `ScopeTest` | `test_data_is_searched_by_default` | data 不是通用产物目录名，默认就该被搜到。 |
| 30 | `ScopeTest` | `test_default_only_prunes_git_and_bytecode` | 默认名单只含 .git 与 __pycache__，跳过数如实报出。 |
| 31 | `ScopeTest` | `test_exclude_echoes_what_was_asked` | 回执原样回显调用方传的排除名单，便于自查是否漏传。 |
| 32 | `ScopeTest` | `test_exclude_names_are_honoured` | 点名排除的目录两个工具都不再搜。 |
| 33 | `ScopeTest` | `test_include_derived_does_not_undo_exclude` | include_derived 只放开默认名单，点名排除的仍排除。 |

## test_renderer_path_contract.py

共 6 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `RendererPathContractTest` | `test_action_registry_is_exposed` | 覆盖「A class whose instances are single test cases」：action registry is exposed |
| 2 | `RendererPathContractTest` | `test_diff_path_is_exposed` | 覆盖「A class whose instances are single test cases」：diff path is exposed |
| 3 | `RendererPathContractTest` | `test_renderer_replacement_restores_previous` | 覆盖「A class whose instances are single test cases」：renderer replacement restores previous |
| 4 | `RendererPathContractTest` | `test_thinking_renderer_is_path_replaceable` | 覆盖「A class whose instances are single test cases」：thinking renderer is path replaceable |
| 5 | `RendererPathContractTest` | `test_tool_view_prefers_path_override` | 覆盖「A class whose instances are single test cases」：tool view prefers path override |
| 6 | `RendererPathContractTest` | `test_ui_catalog_has_no_hardcoded_tree_paths` | 覆盖「A class whose instances are single test cases」：ui catalog has no hardcoded tree paths |

## test_router_slot.py

共 1 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `RouterSlotTest` | `test_replace_router_selection` | 覆盖「A class whose instances are single test cases」：replace router selection |

## test_rules_plugin.py

共 12 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `RulesFragmentTest` | `test_context_source_factory_contributes_one_segment` | 声明式规则来源每个文件贡献一条，同组展示文件总数。 |
| 2 | `RulesFragmentTest` | `test_own_nodes_are_runtime_and_two_providers` | 覆盖「片段声明：三个自有节点 + 一条落到壳层的段外观」：own nodes are runtime and two providers |
| 3 | `RulesFragmentTest` | `test_prompt_section_factory_returns_resource_lines` | 覆盖「片段声明：三个自有节点 + 一条落到壳层的段外观」：prompt section factory returns resource lines |
| 4 | `RulesFragmentTest` | `test_resource_section_marks_missing_dir` | 覆盖「片段声明：三个自有节点 + 一条落到壳层的段外观」：resource section marks missing dir |
| 5 | `RulesFragmentTest` | `test_segment_node_carries_label_and_color` | 覆盖「片段声明：三个自有节点 + 一条落到壳层的段外观」：segment node carries label and color |
| 6 | `RulesRuntimeTest` | `test_cache_reuses_content_until_file_changes` | 覆盖「A class whose instances are single test cases」：cache reuses content until file changes |
| 7 | `RulesRuntimeTest` | `test_count_matches_messages` | 覆盖「A class whose instances are single test cases」：count matches messages |
| 8 | `RulesRuntimeTest` | `test_missing_dir_stays_quiet` | 覆盖「A class whose instances are single test cases」：missing dir stays quiet |
| 9 | `RulesRuntimeTest` | `test_missing_file_read_returns_empty` | 覆盖「A class whose instances are single test cases」：missing file read returns empty |
| 10 | `RulesRuntimeTest` | `test_one_message_per_file_with_prefix` | 覆盖「A class whose instances are single test cases」：one message per file with prefix |
| 11 | `RulesRuntimeTest` | `test_only_markdown_recursive_and_skips_hidden` | 覆盖「A class whose instances are single test cases」：only markdown recursive and skips hidden |
| 12 | `RulesRuntimeTest` | `test_oversized_file_is_skipped` | 覆盖「A class whose instances are single test cases」：oversized file is skipped |

## test_run_registry.py

共 17 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `DrainWindowTest` | `test_end_run_releases_when_idle` | 覆盖「续占必须全程不露出空闲窗口」：end run releases when idle |
| 2 | `DrainWindowTest` | `test_renew_never_exposes_idle_window` | 覆盖「续占必须全程不露出空闲窗口」：renew never exposes idle window |
| 3 | `FileRunRegistryTest` | `test_broken_file_is_treated_as_not_running` | 坏文件不能让读取方崩，也不能把垃圾当成"在跑"。 |
| 4 | `FileRunRegistryTest` | `test_build_switches_implementation_by_directory` | 覆盖「落盘实现：跨实例可见 + 崩溃自愈」：build switches implementation by directory |
| 5 | `FileRunRegistryTest` | `test_stale_entry_self_heals` | 崩溃残留（进程被 kill，心跳停）：超过存活期后应被判为过期并清掉。 |
| 6 | `FileRunRegistryTest` | `test_started_at_matches_in_memory_semantics` | 覆盖「落盘实现：跨实例可见 + 崩溃自愈」：started at matches in memory semantics |
| 7 | `FileRunRegistryTest` | `test_state_is_visible_across_instances` | 核心诉求：另一个实例（另一个 registry 对象）能看到"在跑"。 |
| 8 | `FileRunRegistryTest` | `test_touch_keeps_long_run_alive` | 长任务靠续心跳保活（否则 120 秒的 ping 会被误判成已结束）。 |
| 9 | `FileRunRegistryTest` | `test_two_instances_cannot_both_claim` | 跨实例并发占位只允许一个成功；只靠实例内锁会双成功。 |
| 10 | `InMemoryRunRegistryTest` | `test_claim_release_renew` | 覆盖「纯内存实现：单实例语义」：claim release renew |
| 11 | `InMemoryRunRegistryTest` | `test_renew_preserves_or_resets_started_at_explicitly` | 覆盖「纯内存实现：单实例语义」：renew preserves or resets started at explicitly |
| 12 | `InMemoryRunRegistryTest` | `test_running_cids_snapshot` | 覆盖「纯内存实现：单实例语义」：running cids snapshot |
| 13 | `PidAliveTest` | `test_claim_then_running_is_true_in_this_process` | `claim()` 之后 `running()` 必须为 True（记录里写的是本进程 pid）。 |
| 14 | `PidAliveTest` | `test_exited_process_with_retained_handle_is_reclaimed` | 覆盖「`_pid_alive` 的判活边界」：exited process with retained handle is reclaimed |
| 15 | `PidAliveTest` | `test_invalid_pid_forms_are_dead` | 非法形态不抛异常，一律判死（None / 0 / 负数 / 非数字）。 |
| 16 | `PidAliveTest` | `test_live_pid_is_alive` | 当前进程的 pid 必须判活 —— 这是最直接的判据。 |
| 17 | `PidAliveTest` | `test_nonexistent_pid_is_dead` | 不存在的 pid 必须判死，否则过期记录永远不回收。 |

## test_scan_js_events.py

共 54 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ArrowAnonymousTest` | `test_arrow_callback_is_anonymous` | 覆盖「第 2 条：箭头回调也算匿名，否则全局监听的泄漏会被降级」：arrow callback is anonymous |
| 2 | `ArrowAnonymousTest` | `test_arrow_global_listener_in_render_fn_is_leak_risk` | 覆盖「第 2 条：箭头回调也算匿名，否则全局监听的泄漏会被降级」：arrow global listener in render fn is leak risk |
| 3 | `ArrowAnonymousTest` | `test_async_arrow_callback_is_anonymous` | 覆盖「第 2 条：箭头回调也算匿名，否则全局监听的泄漏会被降级」：async arrow callback is anonymous |
| 4 | `ArrowAnonymousTest` | `test_named_handler_reference_is_not_anonymous` | 负向：具名函数引用可以摘除，不算匿名。 |
| 5 | `ArrowAnonymousTest` | `test_paren_arrow_callback_is_anonymous` | 覆盖「第 2 条：箭头回调也算匿名，否则全局监听的泄漏会被降级」：paren arrow callback is anonymous |
| 6 | `ArrowRenderFnTest` | `test_arrow_assigned_non_render_fn_is_not_render` | 负向：非渲染名的箭头函数不该被当成渲染路径。 |
| 7 | `ArrowRenderFnTest` | `test_arrow_assigned_render_fn_is_named` | 覆盖「第 3 条：箭头函数赋值也要认成具名函数」：arrow assigned render fn is named |
| 8 | `ArrowRenderFnTest` | `test_expression_body_arrow_has_no_span` | 负向：表达式体箭头没有块体，不该吞掉后面的代码。 |
| 9 | `CollectTest` | `test_collects_add_listener_property_and_delegation` | 覆盖「A class whose instances are single test cases」：collects add listener property and delegation |
| 10 | `CollectTest` | `test_collects_inline_html_and_renders_report` | 覆盖「A class whose instances are single test cases」：collects inline html and renders report |
| 11 | `CollectTest` | `test_property_assignment_matches_camel_case` | `onMouseDown` 这类大写事件名也要认，不能只匹配 `on[a-z]+`。 |
| 12 | `CommentTest` | `test_bindings_inside_comments_are_ignored` | 注释里的示例代码不是绑定——块注释与行内 `//` 都不算。 |
| 13 | `CommentTest` | `test_double_slash_inside_string_is_not_a_comment` | URL 里的 `//` 不得把后面的代码当成注释吞掉。 |
| 14 | `DelegateScopeTest` | `test_current_target_contains_is_delegation` | 覆盖「第 5 条：contains 只在事件对象上才算委托」：current target contains is delegation |
| 15 | `DelegateScopeTest` | `test_event_target_closest_is_delegation` | 覆盖「第 5 条：contains 只在事件对象上才算委托」：event target closest is delegation |
| 16 | `DelegateScopeTest` | `test_unrelated_contains_is_not_delegation` | 覆盖「第 5 条：contains 只在事件对象上才算委托」：unrelated contains is not delegation |
| 17 | `EphemeralTest` | `test_bare_assignment_is_recognised` | 模块级申明、函数内懒赋值（无 var 前缀）也要认出来。 |
| 18 | `EphemeralTest` | `test_create_element_and_factory_count_as_new_node` | `createElement` 与本项目 `el()` 工厂都算新建节点。 |
| 19 | `EphemeralTest` | `test_lookup_wins_over_create` | 取节点的函数优先：`getXxx()` 指向已有容器，内部用 createElement 也不算新节点。 |
| 20 | `EphemeralTest` | `test_new_node_binding_is_excluded_as_ephemeral` | 覆盖「A class whose instances are single test cases」：new node binding is excluded as ephemeral |
| 21 | `GuardTest` | `test_container_delegation_in_render_fn_is_not_render_path` | 容器根委托写在渲染函数里也是正确写法，不该报可能累积。 |
| 22 | `GuardTest` | `test_existing_guard_marker_is_recognised` | 项目既有的 `_xxxDelegated` 惯例要被认出来，不能与可疑项同形。 |
| 23 | `LeakRiskTest` | `test_anonymous_callback_is_not_paired` | 覆盖「A class whose instances are single test cases」：anonymous callback is not paired |
| 24 | `LeakRiskTest` | `test_anonymous_global_listener_in_render_fn_is_leak_risk` | 覆盖「A class whose instances are single test cases」：anonymous global listener in render fn is leak risk |
| 25 | `LeakRiskTest` | `test_capture_mismatch_is_not_paired` | 覆盖「A class whose instances are single test cases」：capture mismatch is not paired |
| 26 | `LeakRiskTest` | `test_different_callback_is_not_paired` | 覆盖「A class whose instances are single test cases」：different callback is not paired |
| 27 | `LeakRiskTest` | `test_module_level_global_listener_is_not_leak_risk` | 模块级只绑一次，不是泄漏；负向用例与正向成对，保证判准稳定。 |
| 28 | `LeakRiskTest` | `test_paired_remove_clears_leak_risk` | 同文件、同目标、同事件、同回调、同 capture 才清除泄漏。 |
| 29 | `LoopBodyTest` | `test_binding_after_for_header_is_not_loop` | 负向：循环体结束之后的绑定不算循环内。 |
| 30 | `LoopBodyTest` | `test_create_element_inside_for_is_per_item` | 目标随节点新建也不能顶掉循环内这个结论。 |
| 31 | `LoopBodyTest` | `test_for_in_body_counts_as_loop` | 覆盖「第 1、4 条：语句式循环的循环体必须进 span，光配平头部括号不够」：for in body counts as loop |
| 32 | `LoopBodyTest` | `test_for_loop_body_counts_as_loop` | 覆盖「第 1、4 条：语句式循环的循环体必须进 span，光配平头部括号不够」：for loop body counts as loop |
| 33 | `LoopBodyTest` | `test_for_of_body_counts_as_loop` | 覆盖「第 1、4 条：语句式循环的循环体必须进 span，光配平头部括号不够」：for of body counts as loop |
| 34 | `LoopBodyTest` | `test_while_loop_body_counts_as_loop` | 覆盖「第 1、4 条：语句式循环的循环体必须进 span，光配平头部括号不够」：while loop body counts as loop |
| 35 | `LoopVerdictTest` | `test_binding_after_loop_is_not_per_item` | 循环结束后的绑定不算逐项绑——按花括号配平判，不按缩进或行序。 |
| 36 | `LoopVerdictTest` | `test_binding_inside_loop_is_per_item` | 覆盖「A class whose instances are single test cases」：binding inside loop is per item |
| 37 | `NamedGlobalListenerTest` | `test_named_global_listener_at_module_level_is_global_once` | 负向：模块级只绑一次，具名与否都不算泄漏。 |
| 38 | `NamedGlobalListenerTest` | `test_named_global_listener_in_render_fn_is_leak_risk` | 覆盖「具名回调只代表「能摘除」，不代表「已摘除」」：named global listener in render fn is leak risk |
| 39 | `NamedGlobalListenerTest` | `test_named_global_listener_with_remove_is_global_once` | 负向：真摘了就不算泄漏。 |
| 40 | `NestedRenderContextTest` | `test_binding_in_nested_fn_inside_render_is_render_path` | 覆盖「渲染上下文看整条函数链：绑定写在内层小函数里，外层重建一样会反复安装」：binding in nested fn inside render is render path |
| 41 | `NestedRenderContextTest` | `test_binding_in_nested_fn_outside_render_is_not_render_path` | 负向：外层不叫渲染名时，不能因为嵌套就报渲染路径。 |
| 42 | `ObjectMethodRenderTest` | `test_control_flow_header_is_not_a_method` | 负向：`if(...){` 这类语句头不能被当成对象方法。 |
| 43 | `ObjectMethodRenderTest` | `test_function_valued_object_method_is_named` | 覆盖「对象方法两种写法都要认成具名函数」：function valued object method is named |
| 44 | `ObjectMethodRenderTest` | `test_shorthand_object_method_is_named` | 覆盖「对象方法两种写法都要认成具名函数」：shorthand object method is named |
| 45 | `PairedRemoveTest` | `test_different_event_remove_keeps_leak_risk` | 负向：同目标但事件名不同，不算配对。 |
| 46 | `PairedRemoveTest` | `test_other_element_remove_keeps_leak_risk` | 覆盖「第 6 条：摘除要同目标同事件，别的元素摘同名事件不解绑这一个」：other element remove keeps leak risk |
| 47 | `PairedRemoveTest` | `test_same_target_remove_clears_leak_risk` | 覆盖「第 6 条：摘除要同目标同事件，别的元素摘同名事件不解绑这一个」：same target remove clears leak risk |
| 48 | `ReadGuideTest` | `test_read_guide_counts_match_constants` | 覆盖「第 10 条：文案里的类别数要和常量一致，不靠手写」：read guide counts match constants |
| 49 | `RenderOutputTest` | `test_clean_input_reports_nothing_to_review` | 覆盖「A class whose instances are single test cases」：clean input reports nothing to review |
| 50 | `RenderOutputTest` | `test_report_states_intent_and_read_guide` | 输出本身要写明初衷与读法，换一个会话说不用翻文档也懂。 |
| 51 | `ScopeVerdictTest` | `test_global_container_element_are_distinguished` | 绑全局 / 容器根+closest / 元素自身，是三种不同结论。 |
| 52 | `StringBracketTest` | `test_string_with_paren_does_not_truncate_callback` | 覆盖「第 7 条：配平要跳过字符串，否则回调会被提前截断」：string with paren does not truncate callback |
| 53 | `StringBracketTest` | `test_string_with_paren_keeps_handler_detection` | 负向对照：字符串里的括号不得让具名回调被误判成匿名。 |
| 54 | `StringBracketTest` | `test_template_literal_with_braces_is_skipped` | 覆盖「第 7 条：配平要跳过字符串，否则回调会被提前截断」：template literal with braces is skipped |

## test_scan_scope.py

共 16 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ExplicitDataRootTest` | `test_deeper_root_inside_data_also_disables_it` | 覆盖「显式把搜索根设在 data 里时不剪它：那时的 data 就是要看的内容」：deeper root inside data also disables it |
| 2 | `ExplicitDataRootTest` | `test_name_rules_still_apply_inside_data` | 覆盖「显式把搜索根设在 data 里时不剪它：那时的 data 就是要看的内容」：name rules still apply inside data |
| 3 | `ExplicitDataRootTest` | `test_root_inside_data_disables_the_path_rule` | 覆盖「显式把搜索根设在 data 里时不剪它：那时的 data 就是要看的内容」：root inside data disables the path rule |
| 4 | `OtherDataIsNotPrunedTest` | `test_database_is_not_mistaken_for_data` | 按路径段全等匹配，不是字符串前缀。 |
| 5 | `OtherDataIsNotPrunedTest` | `test_general_derived_names_still_pruned` | .git / __pycache__ 仍按名字剪，与 data 的绝对路径判据并存。 |
| 6 | `OtherDataIsNotPrunedTest` | `test_same_named_data_elsewhere_is_searched` | 覆盖「不是进程根下的 data 一律不剪」：same named data elsewhere is searched |
| 7 | `ProjectRootEndToEndTest` | `test_glob_never_returns_paths_under_data` | 覆盖「端到端：在真实项目根搜索，结果里不该出现 data/ 下的东西」：glob never returns paths under data |
| 8 | `ProjectRootEndToEndTest` | `test_include_derived_never_yields_fewer_entries` | 放开默认名单后条目只会变多，且不再计入剪枝数。 |
| 9 | `RuntimeDataIsPrunedTest` | `test_files_under_runtime_data_are_skipped_by_path` | glob 带目录分隔符的场合按整路径判。 |
| 10 | `RuntimeDataIsPrunedTest` | `test_include_derived_reopens_it` | 覆盖「进程根下的 data 按绝对路径剪掉，不看目录名」：include derived reopens it |
| 11 | `RuntimeDataIsPrunedTest` | `test_parent_traversal_still_prunes_it` | 搜索根在父级时，遍历到 `<root>/data` 一样要剪。 |
| 12 | `RuntimeDataIsPrunedTest` | `test_project_root_prunes_its_own_data` | 覆盖「进程根下的 data 按绝对路径剪掉，不看目录名」：project root prunes its own data |
| 13 | `ScanScopeShapeTest` | `test_explicit_exclude_survives_include_derived` | 覆盖「ScanScope 是冻结值对象：同一份输入给出同一份范围，可安全共享」：explicit exclude survives include derived |
| 14 | `ScanScopeShapeTest` | `test_frozen` | 覆盖「ScanScope 是冻结值对象：同一份输入给出同一份范围，可安全共享」：frozen |
| 15 | `ScanScopeShapeTest` | `test_relative_parts_outside_root_is_empty` | 路径不在 root 下时返回空段：调用方据此按「不排除」处理。 |
| 16 | `ScanScopeShapeTest` | `test_value_equal` | 覆盖「ScanScope 是冻结值对象：同一份输入给出同一份范围，可安全共享」：value equal |

## test_session_context.py

共 22 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `AppWiringTest` | `test_app_exposes_session_contexts` | 覆盖「装配接线（app.py 经注册表按会话解析门控）」：app exposes session contexts |
| 2 | `AppWiringTest` | `test_commit_rejected_when_confirm_lands_in_other_session` | 覆盖「装配接线（app.py 经注册表按会话解析门控）」：commit rejected when confirm lands in other session |
| 3 | `AppWiringTest` | `test_default_bucket_gate_is_canonical` | 覆盖「装配接线（app.py 经注册表按会话解析门控）」：default bucket gate is canonical |
| 4 | `AppWiringTest` | `test_engine_session_runs_on_its_own_gate` | 覆盖「装配接线（app.py 经注册表按会话解析门控）」：engine session runs on its own gate |
| 5 | `AppWiringTest` | `test_gate_for_is_per_conversation` | 覆盖「装配接线（app.py 经注册表按会话解析门控）」：gate for is per conversation |
| 6 | `AppWiringTest` | `test_preview_and_confirm_land_in_same_session_gate` | 覆盖「装配接线（app.py 经注册表按会话解析门控）」：preview and confirm land in same session gate |
| 7 | `ExclusiveGateTest` | `test_gates_are_distinct_instances` | 覆盖「门控每会话独占，跨会话不串扰」：gates are distinct instances |
| 8 | `ExclusiveGateTest` | `test_intent_and_red_light_not_shared` | 覆盖「门控每会话独占，跨会话不串扰」：intent and red light not shared |
| 9 | `ExclusiveGateTest` | `test_preview_snapshot_not_visible_across_sessions` | 覆盖「门控每会话独占，跨会话不串扰」：preview snapshot not visible across sessions |
| 10 | `ExclusiveGateTest` | `test_review_and_reread_state_not_shared` | 覆盖「门控每会话独占，跨会话不串扰」：review and reread state not shared |
| 11 | `IsolationKeyTest` | `test_bucket_key_rules` | 覆盖「会话隔离键」：bucket key rules |
| 12 | `IsolationKeyTest` | `test_empty_and_blank_share_default_bucket` | 覆盖「会话隔离键」：empty and blank share default bucket |
| 13 | `IsolationKeyTest` | `test_whitespace_normalised_but_case_preserved` | 覆盖「会话隔离键」：whitespace normalised but case preserved |
| 14 | `LazyLifecycleTest` | `test_gate_factory_called_once_per_conversation` | 覆盖「懒创建语义」：gate factory called once per conversation |
| 15 | `LazyLifecycleTest` | `test_get_is_readonly_no_side_effect` | 覆盖「懒创建语义」：get is readonly no side effect |
| 16 | `LazyLifecycleTest` | `test_no_context_until_resolved` | 覆盖「懒创建语义」：no context until resolved |
| 17 | `LevelSeparationTest` | `test_session_context_holds_only_session_level_state` | 覆盖「三级上下文不混放」：session context holds only session level state |
| 18 | `ResolutionPathTest` | `test_resolve_uses_current_session_scope` | 覆盖「单解析路径（core.session_scope）」：resolve uses current session scope |
| 19 | `SharedContainerTest` | `test_gate_factory_required` | 覆盖「live 为装配级共享容器」：gate factory required |
| 20 | `SharedContainerTest` | `test_live_shared_by_reference` | 覆盖「live 为装配级共享容器」：live shared by reference |
| 21 | `SharedContainerTest` | `test_shared_live_is_still_partitioned_by_cid` | 覆盖「live 为装配级共享容器」：shared live is still partitioned by cid |
| 22 | `ThreadSafetyTest` | `test_concurrent_first_use_yields_single_context` | 覆盖「线程安全」：concurrent first use yields single context |

## test_session_seq.py

共 28 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `IndexedHotPathTest` | `test_cold_compacted_turn_reads_suffix_from_the_exact_input_boundary` | 覆盖「A class whose instances are single test cases」：cold compacted turn reads suffix from the exact input boundary |
| 2 | `IndexedHotPathTest` | `test_legacy_compacted_turn_persists_its_derived_boundary_after_first_read` | 覆盖「A class whose instances are single test cases」：legacy compacted turn persists its derived boundary after first read |
| 3 | `IndexedHotPathTest` | `test_long_log_is_not_scanned_for_append_confirmation_or_replay` | 覆盖「A class whose instances are single test cases」：long log is not scanned for append confirmation or replay |
| 4 | `IndexedHotPathTest` | `test_model_snapshot_only_reads_new_bytes_after_external_append` | 覆盖「A class whose instances are single test cases」：model snapshot only reads new bytes after external append |
| 5 | `IndexedHotPathTest` | `test_sequence_reservations_are_unique_across_store_instances` | 覆盖「A class whose instances are single test cases」：sequence reservations are unique across store instances |
| 6 | `SeqAssignmentTest` | `test_blank_lines_do_not_shift_positions` | 空行不占号：否则"下一个序号"会随空白漂移。 |
| 7 | `SeqAssignmentTest` | `test_conversation_id_is_not_persisted` | 会话 ID 由文件名承载，落盘行里不存；读回时按会话补进载荷。 |
| 8 | `SeqAssignmentTest` | `test_line_count_matches_next_seq` | `line_count` 就是"下一个可用序号"——`App._seq_next` 靠它播种。 |
| 9 | `SeqAssignmentTest` | `test_load_still_returns_plain_events` | `load()` 的返回形状不变（既有调用方与测试都按纯事件列表用）。 |
| 10 | `SeqAssignmentTest` | `test_seq_continues_across_appends` | 跨批连续：第二批接着第一批的号，不从头开始（约 500 行一批的 flush 依赖此）。 |
| 11 | `SeqAssignmentTest` | `test_seq_is_written_to_each_line` | 覆盖「写入即定位：序号按会话日志位置连续编」：seq is written to each line |
| 12 | `SeqAssignmentTest` | `test_seq_lives_in_payload_and_top_level_only` | 坐标在落盘行里只占顶层 `seq` 一处；业务字段不被污染。 |
| 13 | `SeqEmptyAndErrorTest` | `test_allocate_seq_survives_restart_without_collision` | 重启后重新构造 store 也不能从 0 重发号（否则与磁盘上的坐标撞号）。 |
| 14 | `SeqEmptyAndErrorTest` | `test_append_after_external_edit_does_not_collide` | 外部插入行后追加，新事件不与既有坐标撞号（全局分配器在存储层，不受文件行数影响）。 |
| 15 | `SeqEmptyAndErrorTest` | `test_append_empty_batch_writes_nothing` | 覆盖「A class whose instances are single test cases」：append empty batch writes nothing |
| 16 | `SeqEmptyAndErrorTest` | `test_coordinates_are_global_across_conversations` | 坐标跨会话单调：这是续传游标能只用一条流一个光标的前提。 |
| 17 | `SeqEmptyAndErrorTest` | `test_encrypted_mode_round_trips_seq` | 加密模式下 seq 也必须能读回（它写在明文里，再整体加密）。 |
| 18 | `SeqEmptyAndErrorTest` | `test_non_object_json_lines_do_not_produce_events` | 合法但非对象的行（`"foo"` / `123`）不产生事件，也不影响已有事件的坐标。 |
| 19 | `SeqEmptyAndErrorTest` | `test_tail_across_uses_one_cursor_for_all_conversations` | `tail_across`：一个游标跨会话续传，按坐标升序。 |
| 20 | `SeqEmptyAndErrorTest` | `test_unparseable_line_is_skipped` | 坏行跳过不渲染；已有事件仍保留各自的落盘坐标（坐标来自字段，不靠数位置）。 |
| 21 | `SeqMissingTest` | `test_appended_rows_use_global_seq` | 继续追加时新行用全局坐标，必然大于同文件里的补号。 |
| 22 | `SeqMissingTest` | `test_coordinates_stay_unique_and_monotonic` | 覆盖「缺坐标的行按行位置补号 —— 手写或外部工具产生的日志也要能读」：coordinates stay unique and monotonic |
| 23 | `SeqMissingTest` | `test_missing_seq_falls_back_to_line_position` | 没有坐标的行按行位置补号——足以让"刷新后全量回放"工作。 |
| 24 | `SeqTailTest` | `test_bad_conversation_id_raises_like_load` | 非法 cid 仍要拒绝（防路径穿越）——坐标功能不能成为绕过口。 |
| 25 | `SeqTailTest` | `test_missing_conversation_is_empty_not_error` | 覆盖「`tail_from` 是续传的读取原语」：missing conversation is empty not error |
| 26 | `SeqTailTest` | `test_tail_from_beyond_end_is_empty` | 覆盖「`tail_from` 是续传的读取原语」：tail from beyond end is empty |
| 27 | `SeqTailTest` | `test_tail_from_is_exclusive` | `seq > after` —— 严格大于，游标自身那帧不会重复补。 |
| 28 | `SeqTailTest` | `test_tail_from_negative_returns_everything` | 覆盖「`tail_from` 是续传的读取原语」：tail from negative returns everything |

## test_session_store.py

共 17 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ConversationIdTest` | `test_new_id_is_valid` | 覆盖「会话 ID 校验与生成」：new id is valid |
| 2 | `ConversationIdTest` | `test_valid_and_invalid` | 覆盖「会话 ID 校验与生成」：valid and invalid |
| 3 | `CrossProcessAppendTest` | `test_concurrent_appends_all_visible_after_load` | 读回来也要是 100 条 —— 行数够但解析丢片同样是数据丢失。 |
| 4 | `CrossProcessAppendTest` | `test_concurrent_appends_lose_nothing` | 4 进程 × 25 条并发写同一会话 → 100 条全在，且每行都是合法 JSON。 |
| 5 | `CryptoTest` | `test_concurrent_key_init` | 并发首用（多线程多实例）不双建密钥；各文件均可解密。 |
| 6 | `CryptoTest` | `test_key_reuse_across_instances` | 覆盖「加密 envelope / 模式 / 算法 / 密钥」：key reuse across instances |
| 7 | `CryptoTest` | `test_mixed_plain_and_encrypted` | 覆盖「加密 envelope / 模式 / 算法 / 密钥」：mixed plain and encrypted |
| 8 | `CryptoTest` | `test_roundtrip_local_encrypted` | 覆盖「加密 envelope / 模式 / 算法 / 密钥」：roundtrip local encrypted |
| 9 | `CryptoTest` | `test_tamper_detected` | 覆盖「加密 envelope / 模式 / 算法 / 密钥」：tamper detected |
| 10 | `CryptoTest` | `test_unknown_mode_falls_back_none` | 覆盖「加密 envelope / 模式 / 算法 / 密钥」：unknown mode falls back none |
| 11 | `LayoutTest` | `test_layout_single_file_per_session` | 覆盖「落盘布局」：layout single file per session |
| 12 | `WriteReadTest` | `test_append_empty_noop` | 覆盖「/ ：写入与读取语义」：append empty noop |
| 13 | `WriteReadTest` | `test_corrupt_line_skipped` | 覆盖「/ ：写入与读取语义」：corrupt line skipped |
| 14 | `WriteReadTest` | `test_invalid_cid_rejected` | 覆盖「/ ：写入与读取语义」：invalid cid rejected |
| 15 | `WriteReadTest` | `test_invalid_utf8_bytes_tolerated` | 非法 UTF-8 字节行跳过，其余事件照常读回。 |
| 16 | `WriteReadTest` | `test_missing_file_returns_empty` | 覆盖「/ ：写入与读取语义」：missing file returns empty |
| 17 | `WriteReadTest` | `test_roundtrip_plaintext` | 覆盖「/ ：写入与读取语义」：roundtrip plaintext |

## test_session_tools.py

共 17 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `CreateListTest` | `test_create_alias_name_persona_tags` | 覆盖「公共夹具：临时目录 + 独立 mesh + 装配 app；默认关闭激活器（信封类测试确定性）」：create alias name persona tags |
| 2 | `CreateListTest` | `test_create_batch_count_and_prefix` | 覆盖「公共夹具：临时目录 + 独立 mesh + 装配 app；默认关闭激活器（信封类测试确定性）」：create batch count and prefix |
| 3 | `CreateListTest` | `test_create_single_and_meta` | 覆盖「公共夹具：临时目录 + 独立 mesh + 装配 app；默认关闭激活器（信封类测试确定性）」：create single and meta |
| 4 | `CreateListTest` | `test_list_status_and_sort` | 覆盖「公共夹具：临时目录 + 独立 mesh + 装配 app；默认关闭激活器（信封类测试确定性）」：list status and sort |
| 5 | `MeshCoreTest` | `test_agents_persistence_roundtrip` | 覆盖「公共夹具：临时目录 + 独立 mesh + 装配 app；默认关闭激活器（信封类测试确定性）」：agents persistence roundtrip |
| 6 | `MeshCoreTest` | `test_queue_fifo_and_size` | 覆盖「公共夹具：临时目录 + 独立 mesh + 装配 app；默认关闭激活器（信封类测试确定性）」：queue fifo and size |
| 7 | `MeshCoreTest` | `test_renew_run_keeps_claim` | 覆盖「公共夹具：临时目录 + 独立 mesh + 装配 app；默认关闭激活器（信封类测试确定性）」：renew run keeps claim |
| 8 | `MeshCoreTest` | `test_session_exists_registry_and_callback` | 覆盖「公共夹具：临时目录 + 独立 mesh + 装配 app；默认关闭激活器（信封类测试确定性）」：session exists registry and callback |
| 9 | `MeshCoreTest` | `test_submit_paths` | 覆盖「公共夹具：临时目录 + 独立 mesh + 装配 app；默认关闭激活器（信封类测试确定性）」：submit paths |
| 10 | `MeshCoreTest` | `test_upsert_get_list_roundtrip` | 覆盖「公共夹具：临时目录 + 独立 mesh + 装配 app；默认关闭激活器（信封类测试确定性）」：upsert get list roundtrip |
| 11 | `MultisendBroadcastTest` | `test_broadcast_filters_and_envelope` | 覆盖「公共夹具：临时目录 + 独立 mesh + 装配 app；默认关闭激活器（信封类测试确定性）」：broadcast filters and envelope |
| 12 | `MultisendBroadcastTest` | `test_multisend_partial_and_all_failed` | 覆盖「公共夹具：临时目录 + 独立 mesh + 装配 app；默认关闭激活器（信封类测试确定性）」：multisend partial and all failed |
| 13 | `RunnerE2ETest` | `test_trigger_and_drain` | 覆盖「运行器端到端：触发执行、系统提示注入、队列抽干」：trigger and drain |
| 14 | `SendTest` | `test_send_custom_thread_and_channel` | 覆盖「公共夹具：临时目录 + 独立 mesh + 装配 app；默认关闭激活器（信封类测试确定性）」：send custom thread and channel |
| 15 | `SendTest` | `test_send_queued_envelope_and_wrap` | 覆盖「公共夹具：临时目录 + 独立 mesh + 装配 app；默认关闭激活器（信封类测试确定性）」：send queued envelope and wrap |
| 16 | `SendTest` | `test_send_sender_identity_from_registry` | 覆盖「公共夹具：临时目录 + 独立 mesh + 装配 app；默认关闭激活器（信封类测试确定性）」：send sender identity from registry |
| 17 | `SendTest` | `test_send_validations` | 覆盖「公共夹具：临时目录 + 独立 mesh + 装配 app；默认关闭激活器（信封类测试确定性）」：send validations |

## test_settings_panel.py

共 19 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ApplyHostTest` | `test_apply_pushes_reread_switch_to_existing_sessions` | 保存后「编辑后要求重读」立即推到已有会话的门控，不需重启。 |
| 2 | `ApplyHostTest` | `test_apply_updates_limits` | 覆盖「A class whose instances are single test cases」：apply updates limits |
| 3 | `IniEditTest` | `test_append_does_not_duplicate_a_section` | 覆盖「A class whose instances are single test cases」：append does not duplicate a section |
| 4 | `IniEditTest` | `test_remove_section_leaves_commented_header` | 覆盖「A class whose instances are single test cases」：remove section leaves commented header |
| 5 | `IniEditTest` | `test_update_keeps_comments_and_other_sections` | 覆盖「A class whose instances are single test cases」：update keeps comments and other sections |
| 6 | `PluginSettingsTest` | `test_enable_and_disable_edit_the_manifest` | 覆盖「A class whose instances are single test cases」：enable and disable edit the manifest |
| 7 | `PluginSettingsTest` | `test_fields_schema_creates_real_config_from_form` | 覆盖「A class whose instances are single test cases」：fields schema creates real config from form |
| 8 | `PluginSettingsTest` | `test_kernel_model_tab_is_absent` | 覆盖「A class whose instances are single test cases」：kernel model tab is absent |
| 9 | `PluginSettingsTest` | `test_missing_plugin_config_returns_empty_editor` | 没有真实配置时返回空编辑器；不伪造示例、不落盘。 |
| 10 | `PluginSettingsTest` | `test_missing_plugin_is_not_enabled` | 覆盖「A class whose instances are single test cases」：missing plugin is not enabled |
| 11 | `PluginSettingsTest` | `test_plugin_config_roundtrip_rejects_a_bad_name` | 覆盖「A class whose instances are single test cases」：plugin config roundtrip rejects a bad name |
| 12 | `PluginSettingsTest` | `test_unknown_route` | 覆盖「A class whose instances are single test cases」：unknown route |
| 13 | `SettingsPageAssetsTest` | `test_gear_and_settings_script_are_inlined` | 覆盖「A class whose instances are single test cases」：gear and settings script are inlined |
| 14 | `StructuredPluginConfigTest` | `test_new_model_group_gets_a_generated_id` | 覆盖「声明了 `settings-schema.json` 的插件：按组编辑，密钥不出接口」：new model group gets a generated id |
| 15 | `StructuredPluginConfigTest` | `test_read_masks_the_secret` | 覆盖「声明了 `settings-schema.json` 的插件：按组编辑，密钥不出接口」：read masks the secret |
| 16 | `StructuredPluginConfigTest` | `test_required_field_rejects_an_empty_value` | 覆盖「声明了 `settings-schema.json` 的插件：按组编辑，密钥不出接口」：required field rejects an empty value |
| 17 | `StructuredPluginConfigTest` | `test_save_keeps_other_sections_and_an_untouched_secret` | 覆盖「声明了 `settings-schema.json` 的插件：按组编辑，密钥不出接口」：save keeps other sections and an untouched secret |
| 18 | `StructuredPluginConfigTest` | `test_save_rejects_an_unknown_key` | 覆盖「声明了 `settings-schema.json` 的插件：按组编辑，密钥不出接口」：save rejects an unknown key |
| 19 | `StructuredPluginConfigTest` | `test_textarea_field_roundtrips_multiline` | 覆盖「声明了 `settings-schema.json` 的插件：按组编辑，密钥不出接口」：textarea field roundtrips multiline |

## test_settings_registry.py

共 5 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `SettingsRegistryTest` | `test_drop_plugin_removes_items_and_panels` | 覆盖「A class whose instances are single test cases」：drop plugin removes items and panels |
| 2 | `SettingsRegistryTest` | `test_failed_save_rolls_back_committed_items` | 覆盖「A class whose instances are single test cases」：failed save rolls back committed items |
| 3 | `SettingsRegistryTest` | `test_invalid_select_and_missing_parent` | 覆盖「A class whose instances are single test cases」：invalid select and missing parent |
| 4 | `SettingsRegistryTest` | `test_panel_item_and_save_callback` | 覆盖「A class whose instances are single test cases」：panel item and save callback |
| 5 | `SettingsRegistryTest` | `test_replace_item_and_restore` | 覆盖「A class whose instances are single test cases」：replace item and restore |

## test_silent_except_gate.py

共 10 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `SilentExceptGateRunTest` | `test_main_fails_on_broad_pass` | 覆盖「A class whose instances are single test cases」：main fails on broad pass |
| 2 | `SilentExceptGateRunTest` | `test_main_passes_on_narrow_fallback` | 覆盖「A class whose instances are single test cases」：main passes on narrow fallback |
| 3 | `SilentExceptStructureTest` | `test_arbitrary_call_is_not_a_transform` | 覆盖「A class whose instances are single test cases」：arbitrary call is not a transform |
| 4 | `SilentExceptStructureTest` | `test_broad_pass_is_rejected` | 覆盖「A class whose instances are single test cases」：broad pass is rejected |
| 5 | `SilentExceptStructureTest` | `test_explicit_result_is_recognized` | 覆盖「A class whose instances are single test cases」：explicit result is recognized |
| 6 | `SilentExceptStructureTest` | `test_narrow_return_is_allowed` | 覆盖「A class whose instances are single test cases」：narrow return is allowed |
| 7 | `SilentExceptStructureTest` | `test_pass_in_multi_statement_is_rejected` | 覆盖「A class whose instances are single test cases」：pass in multi statement is rejected |
| 8 | `SilentExceptStructureTest` | `test_report_error_is_recognized` | 覆盖「A class whose instances are single test cases」：report error is recognized |
| 9 | `SilentExceptStructureTest` | `test_report_error_needs_payload` | 覆盖「A class whose instances are single test cases」：report error needs payload |
| 10 | `SilentExceptStructureTest` | `test_suppress_exception_is_rejected` | 覆盖「A class whose instances are single test cases」：suppress exception is rejected |

## test_slot_binder.py

共 7 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `BinderFailureTest` | `test_model_catalog_conflict_is_reported_and_rest_binds` | 目录只认一个权威：第二个来源被拒是留痕不中断，其余节点照常绑定。 |
| 2 | `BinderFailureTest` | `test_one_failure_does_not_stop_the_rest` | 覆盖「单条失败留痕、其余继续」：one failure does not stop the rest |
| 3 | `RealAssemblyBindingTest` | `test_dispose_returns_registries_to_pre_bind_state` | 逐项点名比：宿主工具留着（装配期容器登记），绑定器登记的各类全清空。 |
| 4 | `RealAssemblyBindingTest` | `test_every_bound_route_exists_in_contributions` | 覆盖「真实启动：登记内容与注册表一致，dispose 回到登记前」：every bound route exists in contributions |
| 5 | `RealAssemblyBindingTest` | `test_every_bound_setting_exists_in_settings_registry` | 覆盖「真实启动：登记内容与注册表一致，dispose 回到登记前」：every bound setting exists in settings registry |
| 6 | `RealAssemblyBindingTest` | `test_no_binding_failures` | 覆盖「真实启动：登记内容与注册表一致，dispose 回到登记前」：no binding failures |
| 7 | `RealAssemblyBindingTest` | `test_plugin_tool_count_matches_declared_nodes` | 插件工具数 == 插件声明的 tool 节点数（宿主工具由工具容器登记，不归绑定器）。 |

## test_slot_loader.py

共 65 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `BuildFromConfigTest` | `test_builds_every_declared_node` | 全量配置逐节点构造：session 节点进模板，其余进装配结果。 |
| 2 | `BuildFromConfigTest` | `test_dispose_is_idempotent` | 覆盖「真实配置能被装配器完整消化；不证明已接到启动路径」：dispose is idempotent |
| 3 | `BuildFromConfigTest` | `test_every_path_is_retrievable` | 每个声明路径都能取到值；无 factory 的容器取到的是子节点元组。 |
| 4 | `BuildFromConfigTest` | `test_missing_config_raises_config_error` | 覆盖「真实配置能被装配器完整消化；不证明已接到启动路径」：missing config raises config error |
| 5 | `BuildFromConfigTest` | `test_unresolvable_factory_raises_config_error` | 覆盖「真实配置能被装配器完整消化；不证明已接到启动路径」：unresolvable factory raises config error |
| 6 | `ConfigParseTest` | `test_broken_top_level_rejected` | 覆盖「A class whose instances are single test cases」：broken top level rejected |
| 7 | `ConfigParseTest` | `test_children_and_fixed_are_node_fields` | 覆盖「A class whose instances are single test cases」：children and fixed are node fields |
| 8 | `ConfigParseTest` | `test_children_defaults_to_none` | 覆盖「A class whose instances are single test cases」：children defaults to none |
| 9 | `ConfigParseTest` | `test_container_with_children_is_allowed` | 正向：容器类节点可以持有子节点，不报错。 |
| 10 | `ConfigParseTest` | `test_declared_field_is_accepted` | 集合内字段走正常路径：从字段表现取一个，构造成功。 |
| 11 | `ConfigParseTest` | `test_duplicate_path_rejected` | 覆盖「A class whose instances are single test cases」：duplicate path rejected |
| 12 | `ConfigParseTest` | `test_event_name_must_come_from_constants` | event 节点的事件名必须命中 event_name 常量集。 |
| 13 | `ConfigParseTest` | `test_event_name_outside_constants_is_rejected` | 自造事件名不会崩，只会订阅一个永不发生的事件——静默失效，所以必须报错。 |
| 14 | `ConfigParseTest` | `test_event_names_match_event_name_module` | 校验用的常量集就是从 event_name 模块取的，不另造一份。 |
| 15 | `ConfigParseTest` | `test_event_rule_skips_other_kinds` | 只有 event 节点受此约束；其他 kind 路径里没有事件名是正常的。 |
| 16 | `ConfigParseTest` | `test_field_table_is_derived_not_hand_written` | 白名单从字段表现算：给数据类添一个字段，解析器与门禁自动跟随。 |
| 17 | `ConfigParseTest` | `test_fixed_without_fixed_children_rejected` | 覆盖「A class whose instances are single test cases」：fixed without fixed children rejected |
| 18 | `ConfigParseTest` | `test_has_descendants_is_topology_only` | 主插口判据：有后代即是，叶子不是，中间节点也算。 |
| 19 | `ConfigParseTest` | `test_illegal_children_rejected` | 覆盖「A class whose instances are single test cases」：illegal children rejected |
| 20 | `ConfigParseTest` | `test_kind_and_factory_rules` | 覆盖「A class whose instances are single test cases」：kind and factory rules |
| 21 | `ConfigParseTest` | `test_load_config_reports_unreadable_file` | 覆盖「A class whose instances are single test cases」：load config reports unreadable file |
| 22 | `ConfigParseTest` | `test_minimal_config_and_defaults` | 覆盖「A class whose instances are single test cases」：minimal config and defaults |
| 23 | `ConfigParseTest` | `test_missing_requires_target_rejected` | 覆盖「A class whose instances are single test cases」：missing requires target rejected |
| 24 | `ConfigParseTest` | `test_order_of_different_parents_may_repeat` | 覆盖「A class whose instances are single test cases」：order of different parents may repeat |
| 25 | `ConfigParseTest` | `test_paths_section_is_rejected` | paths 段已取消：子级策略写在节点上，旧写法直接报错而不是静默忽略。 |
| 26 | `ConfigParseTest` | `test_props_are_preserved_verbatim` | props 是声明载荷：四个 ui-* 类型的 props 必须原样保留。 |
| 27 | `ConfigParseTest` | `test_props_default_to_empty` | 覆盖「A class whose instances are single test cases」：props default to empty |
| 28 | `ConfigParseTest` | `test_props_must_be_object` | 覆盖「A class whose instances are single test cases」：props must be object |
| 29 | `ConfigParseTest` | `test_retired_metadata_key_check_applies_to_plugin_nodes` | 同样的拒收对插件节点也生效（解析闸口不分来源）。 |
| 30 | `ConfigParseTest` | `test_retired_metadata_key_is_rejected` | metadata 整字段已取消：留着旧写法必然报错，并指出路径与该写哪个字段。 |
| 31 | `ConfigParseTest` | `test_root_prefix_is_enforced` | 覆盖「A class whose instances are single test cases」：root prefix is enforced |
| 32 | `ConfigParseTest` | `test_setting_factory_yields_decl` | 覆盖「A class whose instances are single test cases」：setting factory yields decl |
| 33 | `ConfigParseTest` | `test_setting_requires_factory` | setting 带 save/load 回调，函数写不进 JSON，所以必须有 factory。 |
| 34 | `ConfigParseTest` | `test_setting_with_keyed_children_is_allowed` | 正向：声明型父插口（children≠none 的 setting）也能持有子节点。 |
| 35 | `ConfigParseTest` | `test_sibling_order_conflict_rejected` | 覆盖「A class whose instances are single test cases」：sibling order conflict rejected |
| 36 | `ConfigParseTest` | `test_tool_cannot_own_children` | 反向：叶子类 kind 下有子节点，必须报错并指明路径与 kind。 |
| 37 | `ConfigParseTest` | `test_undeclared_field_is_rejected` | 集合外任意词一律拒收：不点名任何已知或曾用字段。 |
| 38 | `ConfigParseTest` | `test_unknown_field_is_rejected_with_name` | 未声明字段必须报错：静默丢弃会把「写了但没生效」伪装成「正确」。 |
| 39 | `ResolveBindingsTest` | `test_conflicts_are_rejected` | 覆盖「A class whose instances are single test cases」：conflicts are rejected |
| 40 | `ResolveBindingsTest` | `test_default_chain_has_only_base` | 覆盖「A class whose instances are single test cases」：default chain has only base |
| 41 | `ResolveBindingsTest` | `test_disable_clears_chain_and_propagates_to_subtree` | 覆盖「A class whose instances are single test cases」：disable clears chain and propagates to subtree |
| 42 | `ResolveBindingsTest` | `test_extend_and_wrap_keep_base_sorted_by_order` | 覆盖「A class whose instances are single test cases」：extend and wrap keep base sorted by order |
| 43 | `ResolveBindingsTest` | `test_replace_drops_base` | 覆盖「A class whose instances are single test cases」：replace drops base |
| 44 | `ResolveBindingsTest` | `test_replace_subtree_keeps_subtree_chain` | 覆盖「A class whose instances are single test cases」：replace subtree keeps subtree chain |
| 45 | `ResolveFactoryTest` | `test_rejects_bad_or_non_callable` | 覆盖「A class whose instances are single test cases」：rejects bad or non callable |
| 46 | `ResolveFactoryTest` | `test_resolves_callable` | 覆盖「A class whose instances are single test cases」：resolves callable |
| 47 | `SessionAssemblyTest` | `test_app_stage_only_registers_session_templates` | 覆盖「A class whose instances are single test cases」：app stage only registers session templates |
| 48 | `SessionAssemblyTest` | `test_session_dispose_is_reverse_and_idempotent` | 覆盖「A class whose instances are single test cases」：session dispose is reverse and idempotent |
| 49 | `SessionAssemblyTest` | `test_session_failure_releases_partial_and_keeps_app_clean` | 覆盖「A class whose instances are single test cases」：session failure releases partial and keeps app clean |
| 50 | `SessionAssemblyTest` | `test_session_missing_dependency_raises` | 覆盖「A class whose instances are single test cases」：session missing dependency raises |
| 51 | `SessionAssemblyTest` | `test_session_node_built_once_per_session` | 覆盖「A class whose instances are single test cases」：session node built once per session |
| 52 | `SessionAssemblyTest` | `test_session_stage_resolves_within_session_then_app` | 覆盖「A class whose instances are single test cases」：session stage resolves within session then app |
| 53 | `SlotAssemblyTest` | `test_builds_in_dependency_order_and_passes_requires` | 覆盖「A class whose instances are single test cases」：builds in dependency order and passes requires |
| 54 | `SlotAssemblyTest` | `test_container_receives_children_tuple` | 覆盖「A class whose instances are single test cases」：container receives children tuple |
| 55 | `SlotAssemblyTest` | `test_container_without_factory_collects_children` | 覆盖「A class whose instances are single test cases」：container without factory collects children |
| 56 | `SlotAssemblyTest` | `test_declarative_kinds_yield_spec` | 纯声明类（无 factory）装配结果就是它的 SlotSpec。 |
| 57 | `SlotAssemblyTest` | `test_dispose_is_idempotent_and_continues_after_failure` | 覆盖「A class whose instances are single test cases」：dispose is idempotent and continues after failure |
| 58 | `SlotAssemblyTest` | `test_failure_releases_built_nodes_in_reverse` | 覆盖「A class whose instances are single test cases」：failure releases built nodes in reverse |
| 59 | `SlotAssemblyTest` | `test_missing_dependency_value_raises` | 覆盖「A class whose instances are single test cases」：missing dependency value raises |
| 60 | `SlotAssemblyTest` | `test_unknown_path_raises` | 覆盖「A class whose instances are single test cases」：unknown path raises |
| 61 | `SpecShapeTest` | `test_spec_is_frozen` | 覆盖「A class whose instances are single test cases」：spec is frozen |
| 62 | `TopoOrderTest` | `test_children_follow_order_then_path` | 覆盖「A class whose instances are single test cases」：children follow order then path |
| 63 | `TopoOrderTest` | `test_cycle_is_reported_with_paths` | 覆盖「A class whose instances are single test cases」：cycle is reported with paths |
| 64 | `TopoOrderTest` | `test_declaration_order_does_not_matter` | 覆盖「A class whose instances are single test cases」：declaration order does not matter |
| 65 | `TopoOrderTest` | `test_dependency_precedes_dependent` | 覆盖「A class whose instances are single test cases」：dependency precedes dependent |

## test_slot_merge.py

共 61 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `AncestorFillTest` | `test_declarative_parent_with_children_is_allowed` | 设置面板这类声明型节点可挂子项：判据是 children≠none，不是 kind。 |
| 2 | `AncestorFillTest` | `test_declared_ancestor_keeps_owner_and_is_not_duplicated` | 覆盖「祖先补齐：按层级二分 owner，共用一级容器不得被单个插件夺走」：declared ancestor keeps owner and is not duplicated |
| 3 | `AncestorFillTest` | `test_leaf_declared_as_ancestor_is_rejected` | 覆盖「祖先补齐：按层级二分 owner，共用一级容器不得被单个插件夺走」：leaf declared as ancestor is rejected |
| 4 | `AncestorFillTest` | `test_shared_root_belongs_to_host` | 覆盖「祖先补齐：按层级二分 owner，共用一级容器不得被单个插件夺走」：shared root belongs to host |
| 5 | `AncestorFillTest` | `test_shared_root_is_not_stolen_with_two_plugins` | 覆盖「祖先补齐：按层级二分 owner，共用一级容器不得被单个插件夺走」：shared root is not stolen with two plugins |
| 6 | `AncestorFillTest` | `test_three_generations_filled_for_single_plugin` | 覆盖「祖先补齐：按层级二分 owner，共用一级容器不得被单个插件夺走」：three generations filled for single plugin |
| 7 | `AncestorFillTest` | `test_topo_order_puts_child_before_parent` | 覆盖「祖先补齐：按层级二分 owner，共用一级容器不得被单个插件夺走」：topo order puts child before parent |
| 8 | `MergeConflictTest` | `test_dangling_requires_names_source` | 覆盖「A class whose instances are single test cases」：dangling requires names source |
| 9 | `MergeConflictTest` | `test_duplicate_path_within_one_fragment` | 同一片段内重复声明同一条 path，报出两处。 |
| 10 | `MergeConflictTest` | `test_frozen_subtree_check` | 冻结子树的跨片段侵占由 _frozen_overrides 判定。 |
| 11 | `MergeConflictTest` | `test_missing_static_fragment` | 覆盖「A class whose instances are single test cases」：missing static fragment |
| 12 | `MergeConflictTest` | `test_order_conflict_in_same_parent` | 同一父节点下两个节点占同一个 order。 |
| 13 | `MergeConflictTest` | `test_paths_section_in_fragment_is_rejected` | 片段里出现 paths 段直接报错，并带上来源。 |
| 14 | `MergeConflictTest` | `test_plugin_fragment_cannot_reach_static_path` | 插件片段写静态路径：路径不在本插件可声明范围内，报出路径与插件名。 |
| 15 | `MergeConflictTest` | `test_plugin_fragment_out_of_own_prefix` | 声明另一个插件前缀下的路径：没有授权，报出路径与插件名。 |
| 16 | `MergeConflictTest` | `test_same_fragment_child_of_frozen_is_allowed` | 同一片段内冻结节点带子节点不算被覆盖。 |
| 17 | `MergeShapeTest` | `test_merge_is_not_assembly` | 合并只返回配置，不构造节点。 |
| 18 | `MergeShapeTest` | `test_root_and_version_come_from_static` | 覆盖「A class whose instances are single test cases」：root and version come from static |
| 19 | `MergeShapeTest` | `test_static_owner_defaults_to_host` | 覆盖「A class whose instances are single test cases」：static owner defaults to host |
| 20 | `MergeTest` | `test_bad_factory_shape_is_rejected_after_merge` | factory 形状校验同样要对成品配置生效。 |
| 21 | `MergeTest` | `test_disabled_plugin_fragment_is_skipped` | 覆盖「A class whose instances are single test cases」：disabled plugin fragment is skipped |
| 22 | `MergeTest` | `test_empty_subagent_tools_differs_from_absent` | 声明为空与未声明是两回事：[] 入字典，缺键则不入。 |
| 23 | `MergeTest` | `test_missing_enabled_key_counts_as_enabled` | 覆盖「A class whose instances are single test cases」：missing enabled key counts as enabled |
| 24 | `MergeTest` | `test_plugin_can_require_static_node` | 覆盖「A class whose instances are single test cases」：plugin can require static node |
| 25 | `MergeTest` | `test_plugin_fragment_is_collected_with_owner` | 覆盖「A class whose instances are single test cases」：plugin fragment is collected with owner |
| 26 | `MergeTest` | `test_plugin_without_fragment_is_ignored` | 覆盖「A class whose instances are single test cases」：plugin without fragment is ignored |
| 27 | `MergeTest` | `test_shell_node_without_factory_is_rejected` | 合并路径也必须拦下空壳节点，否则「声明了但没实现」会一路上线。 |
| 28 | `MergeTest` | `test_static_only` | 覆盖「A class whose instances are single test cases」：static only |
| 29 | `OwnersGrantTest` | `test_authorized_prefix_is_declarable` | 被授权给本插件的前缀下声明的路径通过，且 owner 是授权值。 |
| 30 | `OwnersGrantTest` | `test_same_path_is_rejected_for_unauthorized_plugin` | 同一条路径换一个未获授权的插件就报错——挡的是授权，不是路径。 |
| 31 | `ProvidesTest` | `test_fixed_parent_accepts_listed_child_only` | 覆盖「provides 的父插口判定：只看父节点自己的 children」：fixed parent accepts listed child only |
| 32 | `ProvidesTest` | `test_fixed_parent_rejects_unlisted_child` | 覆盖「provides 的父插口判定：只看父节点自己的 children」：fixed parent rejects unlisted child |
| 33 | `ProvidesTest` | `test_keyed_parent_accepts_contribution` | 父节点 children=keyed：贡献被接受，owner 取父插口（宿主）。 |
| 34 | `ProvidesTest` | `test_none_parent_rejects_contribution` | 父节点存在但 children=none：报不接受贡献，并指明父路径。 |
| 35 | `ProvidesTest` | `test_undeclared_parent_is_reported` | 覆盖「provides 的父插口判定：只看父节点自己的 children」：undeclared parent is reported |
| 36 | `RealRepoTest` | `test_ai_cosplay_event_names_come_from_constants` | event 节点的事件名必须是 event_name 里的常量值。 |
| 37 | `RealRepoTest` | `test_ai_cosplay_factories_all_exist` | 片段引用的每个 ai_cosplay 工厂，都必须真的存在于 plugin.py 里。 |
| 38 | `RealRepoTest` | `test_ai_cosplay_fragment_shape` | 片段形状：runtime 1 / tool 1 / route 3 / event 1 / provider 1。 |
| 39 | `RealRepoTest` | `test_ai_cosplay_has_no_legacy_registration_calls` | 旧注册 API 彻底消失：plugin.py 里不得再有任何 `ctx.add_*` 之类的调用。 |
| 40 | `RealRepoTest` | `test_ai_cosplay_panel_is_ui_control` | 左栏面板是控件（带动作与脚本），不是可再被填的插口。 |
| 41 | `RealRepoTest` | `test_ai_cosplay_routes_keep_their_methods` | 三个路由的 HTTP 方法保持现状：config/status 为 GET，played 为 POST。 |
| 42 | `RealRepoTest` | `test_all_repo_fragments_merge` | 覆盖「仓库根的真实片段集合必须可合并：任何插件片段写坏，这里就红」：all repo fragments merge |
| 43 | `RealRepoTest` | `test_base_settings_declares_own_fields` | base_settings 自己只声明 12 条字段；interface 里那条 theme_style 是外来贡献。 |
| 44 | `RealRepoTest` | `test_base_settings_interface_accepts_foreign_setting` | interface 的 fixed 里备好了 theme_style 的位置（由 theme_style 插件 provides）。 |
| 45 | `RealRepoTest` | `test_base_settings_panels_match_declaration` | 四个面板的 children 与 fixed 必须与 plugin-ui.json 一致。 |
| 46 | `RealRepoTest` | `test_every_declared_props_survives_merge` | 防回潮：片段里写的每一条 props 都必须逐字出现在合并结果里。 |
| 47 | `RealRepoTest` | `test_knowledge_fragment_nodes_and_owner` | 覆盖「仓库根的真实片段集合必须可合并：任何插件片段写坏，这里就红」：knowledge fragment nodes and owner |
| 48 | `RealRepoTest` | `test_no_fragment_carries_retired_metadata_key` | 防回潮：仓库里任何片段都不得再出现 metadata（字段已取消）。 |
| 49 | `RealRepoTest` | `test_static_fragment_has_no_plugin_path` | 静态片段不得含 app/plugins/ 路径：插件的东西全由插件自己的片段提供。 |
| 50 | `RealRepoTest` | `test_theme_style_fills_reserved_slot_in_repo` | 真实仓库里的跨插件预留槽位：base_settings 预留，theme_style 填入。 |
| 51 | `RealRepoTest` | `test_theme_style_setting_decl_matches_plugin` | theme_style 的 SettingDecl 七个字段必须与 plugin.py 里的声明逐条对齐。 |
| 52 | `RealRepoTest` | `test_ui_kinds_are_the_only_ui_spelling` | 粗粒度的 ui 已拆成四个 kind；出现 ui 即回潮。 |
| 53 | `RealRepoTest` | `test_ui_nodes_carry_their_props` | ui-* 节点的标签/动作/绑定/脚本全靠 props，声明类节点不允许空载荷。 |
| 54 | `RealRepoTest` | `test_visual_operator_2_fragment_shape` | 29 个声明节点：runtime 1 / tool 20 / route 4 / provider 2 / event 1 + 1 条 provides。 |
| 55 | `RealRepoTest` | `test_visual_operator_2_owner_and_factories` | 节点全归本插件，factory 互异且逐个可解析，requires 全指向同一 runtime。 |
| 56 | `RealRepoTest` | `test_visual_operator_2_prompt_slots_semantics` | 钩子落 user-messages、提示词段落 system-appends，且 after_tools 保留。 |
| 57 | `RealRepoTest` | `test_visual_operator_2_route_methods` | 四条授权路由的 HTTP 方法保持现状。 |
| 58 | `RealRepoTest` | `test_visual_operator_runtime_is_shared` | 12 个节点共用一份 runtime：captures 只有一份的接线前提。 |
| 59 | `RealRepoTest` | `test_visual_operator_tool_nodes_resolve` | 12 个 tool 节点：factory 互不相同、全部可解析、requires 指向同一个 runtime。 |
| 60 | `ReservedSlotTest` | `test_reserved_slot_can_be_filled_by_another_plugin` | 覆盖「跨插件预留槽位：fixed 白名单里写一个本插件没有的子名，由别的插件填」：reserved slot can be filled by another plugin |
| 61 | `ReservedSlotTest` | `test_unreserved_name_is_still_rejected` | 预留是「只开一个口子」，不是取消白名单。 |

## test_slot_registry.py

共 13 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `SlotRegistryTest` | `test_bind_unknown_path_rejected` | 绑定未注册的插口必须报错，且错误里点名该路径。 |
| 2 | `SlotRegistryTest` | `test_contract_version_mismatch_rejected` | 覆盖「A class whose instances are single test cases」：contract version mismatch rejected |
| 3 | `SlotRegistryTest` | `test_describe_does_not_expose_implementation_objects` | 覆盖「A class whose instances are single test cases」：describe does not expose implementation objects |
| 4 | `SlotRegistryTest` | `test_drop_owner_removes_bindings` | 覆盖「A class whose instances are single test cases」：drop owner removes bindings |
| 5 | `SlotRegistryTest` | `test_execution_snapshot_freezes_bindings` | 覆盖「A class whose instances are single test cases」：execution snapshot freezes bindings |
| 6 | `SlotRegistryTest` | `test_extend_collection` | 覆盖「A class whose instances are single test cases」：extend collection |
| 7 | `SlotRegistryTest` | `test_priority_and_active_binding` | 覆盖「A class whose instances are single test cases」：priority and active binding |
| 8 | `SlotRegistryTest` | `test_replace_and_unbind_restores_default` | 覆盖「A class whose instances are single test cases」：replace and unbind restores default |
| 9 | `SlotRegistryTest` | `test_replace_subtree_applies_to_children` | 覆盖「A class whose instances are single test cases」：replace subtree applies to children |
| 10 | `SlotRegistryTest` | `test_same_priority_conflict_rejected` | 覆盖「A class whose instances are single test cases」：same priority conflict rejected |
| 11 | `SlotRegistryTest` | `test_slot_duplicate_rejected` | 覆盖「A class whose instances are single test cases」：slot duplicate rejected |
| 12 | `SlotRegistryTest` | `test_transaction_rolls_back_new_slot` | 覆盖「A class whose instances are single test cases」：transaction rolls back new slot |
| 13 | `SlotRegistryTest` | `test_wrap_receives_base` | 覆盖「A class whose instances are single test cases」：wrap receives base |

## test_slot_replaceable.py

共 20 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `DescendantDeclarationTest` | `test_override_under_disabled_subtree_is_rejected` | 覆盖「覆盖不得声明后代：已换掉/禁用的子树下再写覆盖，必须拒」：override under disabled subtree is rejected |
| 2 | `DescendantDeclarationTest` | `test_override_under_replaced_subtree_is_rejected` | 覆盖「覆盖不得声明后代：已换掉/禁用的子树下再写覆盖，必须拒」：override under replaced subtree is rejected |
| 3 | `EffectiveViewTest` | `test_disable_drops_node_and_descendants` | 覆盖「有效视图本身：覆盖求值后即弃，不留第二本账」：disable drops node and descendants |
| 4 | `EffectiveViewTest` | `test_extend_is_reported_not_ignored` | 覆盖「有效视图本身：覆盖求值后即弃，不留第二本账」：extend is reported not ignored |
| 5 | `EffectiveViewTest` | `test_no_overrides_returns_declaration_unchanged` | 覆盖「有效视图本身：覆盖求值后即弃，不留第二本账」：no overrides returns declaration unchanged |
| 6 | `EffectiveViewTest` | `test_view_carries_no_overrides` | 覆盖「有效视图本身：覆盖求值后即弃，不留第二本账」：view carries no overrides |
| 7 | `FrozenSubtreeTest` | `test_frozen_paths_include_descendants` | 覆盖「c：冻结是子树属性，自身与后代都拒，文案含路径与 frozen」：frozen paths include descendants |
| 8 | `FrozenSubtreeTest` | `test_frozen_self_and_descendants_reject_overrides` | 覆盖「c：冻结是子树属性，自身与后代都拒，文案含路径与 frozen」：frozen self and descendants reject overrides |
| 9 | `FrozenSubtreeTest` | `test_non_frozen_sibling_still_replaceable` | 覆盖「c：冻结是子树属性，自身与后代都拒，文案含路径与 frozen」：non frozen sibling still replaceable |
| 10 | `KernelReplaceChildTest` | `test_child_replacement_keeps_parent_and_siblings` | 覆盖「b + d（内核侧）：换子插口，父与兄弟实现不变」：child replacement keeps parent and siblings |
| 11 | `KernelReplaceSubtreeTest` | `test_descendants_are_not_constructed` | 覆盖「a + d（内核侧）：主插口被整棵替换，全部后代从有效视图消失」：descendants are not constructed |
| 12 | `KernelReplaceSubtreeTest` | `test_every_descendant_disappears_from_effective_view` | 覆盖「a + d（内核侧）：主插口被整棵替换，全部后代从有效视图消失」：every descendant disappears from effective view |
| 13 | `KernelReplaceSubtreeTest` | `test_no_node_receives_the_replaced_implementation` | 覆盖「a + d（内核侧）：主插口被整棵替换，全部后代从有效视图消失」：no node receives the replaced implementation |
| 14 | `KernelReplaceSubtreeTest` | `test_siblings_and_unrelated_nodes_untouched` | 覆盖「a + d（内核侧）：主插口被整棵替换，全部后代从有效视图消失」：siblings and unrelated nodes untouched |
| 15 | `PluginSideReplaceTest` | `test_plugin_node_is_replaceable` | 覆盖「d（插件侧）：插件声明的节点同样可换，与内核一视同仁」：plugin node is replaceable |
| 16 | `PluginSideReplaceTest` | `test_plugin_subtree_replacement_drops_descendants` | 覆盖「d（插件侧）：插件声明的节点同样可换，与内核一视同仁」：plugin subtree replacement drops descendants |
| 17 | `RealRepoReplaceTest` | `test_plugin_tool_slot_is_replaceable_in_real_config` | 覆盖「真实合并配置上换一个插件主插口：后代消失，其余不受影响」：plugin tool slot is replaceable in real config |
| 18 | `RealRepoReplaceTest` | `test_real_config_holds_no_overrides_by_default` | 覆盖「真实合并配置上换一个插件主插口：后代消失，其余不受影响」：real config holds no overrides by default |
| 19 | `RealRepoReplaceTest` | `test_replacement_keeps_slot_owner_and_uses_script_origin` | 覆盖「真实合并配置上换一个插件主插口：后代消失，其余不受影响」：replacement keeps slot owner and uses script origin |
| 20 | `StructuralFieldTest` | `test_structural_fields_are_rejected` | 覆盖「覆盖不得改形状：结构字段出现即拒，文案指明须走下一轮快照」：structural fields are rejected |

## test_slot_snapshot.py

共 37 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ConfigImmutabilityTest` | `test_caller_config_is_not_frozen` | 冻结只作用于副本，调用方传进来的对象仍可正常使用。 |
| 2 | `ConfigImmutabilityTest` | `test_frozen_config_still_reads` | 覆盖「快照的 config 必须真只读：frozen 只锁字段赋值，不锁字段内容」：frozen config still reads |
| 3 | `ConfigImmutabilityTest` | `test_rebuilt_config_is_also_frozen` | 覆盖「快照的 config 必须真只读：frozen 只锁字段赋值，不锁字段内容」：rebuilt config is also frozen |
| 4 | `ConfigImmutabilityTest` | `test_sources_cannot_be_written_through` | 覆盖「快照的 config 必须真只读：frozen 只锁字段赋值，不锁字段内容」：sources cannot be written through |
| 5 | `ConfigImmutabilityTest` | `test_specs_cannot_be_written_through` | 覆盖「快照的 config 必须真只读：frozen 只锁字段赋值，不锁字段内容」：specs cannot be written through |
| 6 | `ConfigImmutabilityTest` | `test_subagent_tools_cannot_be_written_through` | 覆盖「快照的 config 必须真只读：frozen 只锁字段赋值，不锁字段内容」：subagent tools cannot be written through |
| 7 | `NodeImmutabilityTest` | `test_frozen_node_equals_original_but_is_not_it` | 归一化值相等、身份必须不同：冻成原物就等于没冻。 |
| 8 | `NodeImmutabilityTest` | `test_nested_props_are_frozen_too` | 嵌套层同病：props 里再套一层 dict 也是同样可写的。 |
| 9 | `NodeImmutabilityTest` | `test_no_mutable_container_survives_anywhere` | 收口断言：快照全部节点的 requires/props 不得残留可变容器。 |
| 10 | `NodeImmutabilityTest` | `test_original_nodes_stay_writable` | 装配方还要用原配置，冻结不得污染源对象。 |
| 11 | `NodeImmutabilityTest` | `test_original_sequences_stay_lists` | 冻结只作用于副本：原配置里的 list 必须仍是 list 且可写。 |
| 12 | `NodeImmutabilityTest` | `test_props_cannot_be_written_through` | 覆盖「节点内部的字典字段也必须锁死：只冻装节点的映射等于只锁了一半」：props cannot be written through |
| 13 | `NodeImmutabilityTest` | `test_rebuilt_nodes_are_frozen` | 覆盖「节点内部的字典字段也必须锁死：只冻装节点的映射等于只锁了一半」：rebuilt nodes are frozen |
| 14 | `NodeImmutabilityTest` | `test_requires_cannot_be_written_through` | 覆盖「节点内部的字典字段也必须锁死：只冻装节点的映射等于只锁了一半」：requires cannot be written through |
| 15 | `NodeImmutabilityTest` | `test_sequences_become_tuples` | 序列必须转 tuple：list 能 append，等于只读有洞。 |
| 16 | `NodeImmutabilityTest` | `test_serialization_matches_original` | 序列化逐字相同：对外契约不变。 |
| 17 | `RealRepoSerializationTest` | `test_no_mutable_container_in_real_repo` | 收口证据：真实仓库全部节点的 requires/props 不得残留任何可变容器。 |
| 18 | `RealRepoSerializationTest` | `test_real_repo_lists_became_tuples` | 真实载荷里的列表已全部转 tuple，且原配置里的仍是 list。 |
| 19 | `RealRepoSerializationTest` | `test_serialization_is_byte_identical` | 覆盖「真实仓库取样：一个带 options 的 setting、一个带脚本样式的 ui-control…」：serialization is byte identical |
| 20 | `RealRepoSerializationTest` | `test_values_equal_and_identity_differs` | 覆盖「真实仓库取样：一个带 options 的 setting、一个带脚本样式的 ui-control…」：values equal and identity differs |
| 21 | `SessionScopeTest` | `test_rebuild_also_filters_session_instances` | 覆盖「A class whose instances are single test cases」：rebuild also filters session instances |
| 22 | `SessionScopeTest` | `test_session_instances_never_enter_snapshot` | session 实例跨会话各不相同，固化进快照就会串实例。 |
| 23 | `SnapshotImmutabilityTest` | `test_built_mapping_rejects_writes` | 覆盖「A class whose instances are single test cases」：built mapping rejects writes |
| 24 | `SnapshotImmutabilityTest` | `test_paths_and_get` | 覆盖「A class whose instances are single test cases」：paths and get |
| 25 | `SnapshotImmutabilityTest` | `test_snapshot_dataclass_is_frozen` | 覆盖「A class whose instances are single test cases」：snapshot dataclass is frozen |
| 26 | `StaleResultTest` | `test_result_from_current_version_is_accepted` | 覆盖「A class whose instances are single test cases」：result from current version is accepted |
| 27 | `StaleResultTest` | `test_result_from_old_version_is_rejected` | 覆盖「A class whose instances are single test cases」：result from old version is rejected |
| 28 | `StoreOwnershipTest` | `test_snapshot_is_stable_across_readers` | 轮内多个读取点问同一个 store，拿到的是同一份快照。 |
| 29 | `StoreOwnershipTest` | `test_store_has_no_module_level_singleton` | 覆盖「A class whose instances are single test cases」：store has no module level singleton |
| 30 | `StoreOwnershipTest` | `test_two_stores_are_independent` | 两个 store 各自独立、版本互不共享；唯一性靠注入而非全局单例。 |
| 31 | `TurnBoundaryTest` | `test_next_turn_sees_staged_change` | 覆盖「A class whose instances are single test cases」：next turn sees staged change |
| 32 | `TurnBoundaryTest` | `test_rebuild_only_once_per_turn` | 同一轮即便多次 begin_turn，也只在有待生效变更时重建一次。 |
| 33 | `TurnBoundaryTest` | `test_same_snapshot_object_when_nothing_changed` | 没有注册/注销时不得重建，也不得深拷 223 个节点。 |
| 34 | `TurnBoundaryTest` | `test_staged_change_not_visible_within_turn` | 轮内注册只进待生效集合，当前快照看不到。 |
| 35 | `TurnBoundaryTest` | `test_staged_change_without_rebuild_entry_is_rejected` | 覆盖「A class whose instances are single test cases」：staged change without rebuild entry is rejected |
| 36 | `UnknownPathTest` | `test_unknown_path_in_rebuild_is_rejected` | 覆盖「A class whose instances are single test cases」：unknown path in rebuild is rejected |
| 37 | `UnknownPathTest` | `test_unknown_path_is_rejected` | 装配结果出现配置没有的路径 = 合并与装配不同步，不得静默丢弃。 |

## test_slot_two_roots.py

共 6 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `TwoRootsTest` | `test_default_plugins_root_is_repo_plugins` | 不传 plugins_root 时缺省是 `<repo>/plugins`，现有行为不变。 |
| 2 | `TwoRootsTest` | `test_factory_resolves_against_config_plugins_root` | 工厂解析根就是 config.plugins_root：临时插件根的插件能被导入。 |
| 3 | `TwoRootsTest` | `test_fragment_comes_from_given_plugins_root` | 片段从传进来的插件根收，不从 `<repo>/plugins` 收。 |
| 4 | `TwoRootsTest` | `test_missing_plugins_root_is_an_explicit_error` | 单片段解析（无插件根）遇到插件 factory：明确报错，不猜路径。 |
| 5 | `TwoRootsTest` | `test_plugins_root_is_carried_into_config` | 覆盖「`plugins_root` 决定片段来源，也决定工厂解析根」：plugins root is carried into config |
| 6 | `TwoRootsTest` | `test_repo_plugins_dir_is_not_scanned_when_root_given` | 仓库自己的 `plugins/` 有片段也不该被收进来。 |

## test_source_snapshot.py

共 10 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ChainPassDropsSnapshotTest` | `test_halted_pass_still_drops_the_snapshot` | 覆盖「一趟开始时收集，结束时丢掉；同一趟里多次装配只收集一次」：halted pass still drops the snapshot |
| 2 | `ChainPassDropsSnapshotTest` | `test_one_pass_collects_once_and_drops_when_the_pass_ends` | 覆盖「一趟开始时收集，结束时丢掉；同一趟里多次装配只收集一次」：one pass collects once and drops when the pass ends |
| 3 | `CollectOncePerPassTest` | `test_bump_forces_recollection` | 覆盖「注入源在一趟装配里只被收集一次」：bump forces recollection |
| 4 | `CollectOncePerPassTest` | `test_disposing_a_source_bumps_version` | 覆盖「注入源在一趟装配里只被收集一次」：disposing a source bumps version |
| 5 | `CollectOncePerPassTest` | `test_explicit_refresh_always_recollects` | 覆盖「注入源在一趟装配里只被收集一次」：explicit refresh always recollects |
| 6 | `CollectOncePerPassTest` | `test_pass_builds_at_start_and_drops_at_end` | 覆盖「注入源在一趟装配里只被收集一次」：pass builds at start and drops at end |
| 7 | `CollectOncePerPassTest` | `test_registering_a_source_bumps_by_itself` | 覆盖「注入源在一趟装配里只被收集一次」：registering a source bumps by itself |
| 8 | `CollectOncePerPassTest` | `test_repeated_assembly_shares_one_snapshot` | 覆盖「注入源在一趟装配里只被收集一次」：repeated assembly shares one snapshot |
| 9 | `SegmentsStayAlignedTest` | `test_alignment_after_repeated_assembly` | 覆盖「段表与数量表必须逐条对齐（错位会让浮层显示别人的数字）」：alignment after repeated assembly |
| 10 | `SegmentsStayAlignedTest` | `test_repeated_assembly_does_not_grow_rows` | 覆盖「段表与数量表必须逐条对齐（错位会让浮层显示别人的数字）」：repeated assembly does not grow rows |

## test_standards_manifest.py

共 3 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `StandardsManifestGateTest` | `test_current_manifest_matches_constants` | 覆盖「A class whose instances are single test cases」：current manifest matches constants |
| 2 | `StandardsManifestGateTest` | `test_missing_extra_and_version_are_reported` | 覆盖「A class whose instances are single test cases」：missing extra and version are reported |
| 3 | `StandardsManifestGateTest` | `test_skills_disabled_is_skipped` | 覆盖「A class whose instances are single test cases」：skills disabled is skipped |

## test_startup_encoding.py

共 2 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `StartupEncodingTest` | `test_native_console_uses_utf8_codepage` | 覆盖「A class whose instances are single test cases」：native console uses utf8 codepage |
| 2 | `StartupEncodingTest` | `test_redirected_logs_are_utf8_in_legacy_environment` | 覆盖「A class whose instances are single test cases」：redirected logs are utf8 in legacy environment |

## test_stop_operations.py

共 10 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `StopOperationsTest` | `test_failed_cleanup_remains_blocking_until_explicit_retry` | 覆盖「A class whose instances are single test cases」：failed cleanup remains blocking until explicit retry |
| 2 | `StopOperationsTest` | `test_invalid_wait_budget_is_rejected_before_submitting_stop` | 覆盖「A class whose instances are single test cases」：invalid wait budget is rejected before submitting stop |
| 3 | `StopOperationsTest` | `test_returns_before_cleanup_and_deduplicates_pending_requests` | 覆盖「A class whose instances are single test cases」：returns before cleanup and deduplicates pending requests |
| 4 | `StopOperationsTest` | `test_shutdown_reports_turn_and_cleanup_timeouts_independently` | 覆盖「A class whose instances are single test cases」：shutdown reports turn and cleanup timeouts independently |
| 5 | `StopOperationsTest` | `test_stop_fences_inflight_start_even_after_cleanup_already_completed` | 覆盖「A class whose instances are single test cases」：stop fences inflight start even after cleanup already completed |
| 6 | `StopOperationsTest` | `test_stop_requested_means_signal_delivered_in_pending_completed_and_failed_states` | 覆盖「A class whose instances are single test cases」：stop requested means signal delivered in pending completed and failed states |
| 7 | `StopOperationsTest` | `test_sync_wait_timeout_keeps_original_operation_and_can_query_after_completion` | 覆盖「A class whose instances are single test cases」：sync wait timeout keeps original operation and can query after completion |
| 8 | `StopOperationsTest` | `test_thread_start_failure_is_queryable_and_retryable` | 覆盖「A class whose instances are single test cases」：thread start failure is queryable and retryable |
| 9 | `StopOperationsTest` | `test_wait_includes_deferred_dispatch_without_blocking_new_turn` | 覆盖「A class whose instances are single test cases」：wait includes deferred dispatch without blocking new turn |
| 10 | `StopOperationsTest` | `test_wait_targets_only_its_operation_and_does_not_join_other_sessions` | 覆盖「A class whose instances are single test cases」：wait targets only its operation and does not join other sessions |

## test_stop_ui.py

共 4 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `StopUITest` | `test_definite_cleanup_failure_retries_stop_instead_of_querying_failed_operation` | 覆盖「A class whose instances are single test cases」：definite cleanup failure retries stop instead of querying failed operation |
| 2 | `StopUITest` | `test_failure_retry_and_pending_queries_keep_conversation` | 覆盖「A class whose instances are single test cases」：failure retry and pending queries keep conversation |
| 3 | `StopUITest` | `test_hung_fetch_and_hung_response_body_abort_without_polling_forever` | 覆盖「A class whose instances are single test cases」：hung fetch and hung response body abort without polling forever |
| 4 | `StopUITest` | `test_observation_deadline_stops_polling_and_continue_reuses_original_id` | 覆盖「A class whose instances are single test cases」：observation deadline stops polling and continue reuses original id |

## test_stream_control.py

共 9 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `StreamControlTest` | `test_blocked_abort_cannot_block_turn_or_other_abort_actions` | 覆盖「A class whose instances are single test cases」：blocked abort cannot block turn or other abort actions |
| 2 | `StreamControlTest` | `test_cancel_before_connection_returns_closes_late_transport` | 覆盖「A class whose instances are single test cases」：cancel before connection returns closes late transport |
| 3 | `StreamControlTest` | `test_cancel_blocked_read_aborts_transport_and_exits` | 覆盖「A class whose instances are single test cases」：cancel blocked read aborts transport and exits |
| 4 | `StreamControlTest` | `test_child_completion_keeps_parent_running_and_detaches` | 覆盖「A class whose instances are single test cases」：child completion keeps parent running and detaches |
| 5 | `StreamControlTest` | `test_failure_and_order_are_preserved` | 覆盖「A class whose instances are single test cases」：failure and order are preserved |
| 6 | `StreamControlTest` | `test_independent_call_survives_another_stream_cancel` | 覆盖「A class whose instances are single test cases」：independent call survives another stream cancel |
| 7 | `StreamControlTest` | `test_reader_start_failure_detaches_from_parent` | 覆盖「A class whose instances are single test cases」：reader start failure detaches from parent |
| 8 | `StreamControlTest` | `test_real_http_stream_without_data_is_closed_on_stop` | 覆盖「A class whose instances are single test cases」：real http stream without data is closed on stop |
| 9 | `StreamControlTest` | `test_stopped_call_never_opens_provider` | 覆盖「A class whose instances are single test cases」：stopped call never opens provider |

## test_subagent.py

共 21 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `BackgroundNoticeReportTest` | `test_duplicate_turn_end_event_reports_once` | 覆盖「A class whose instances are single test cases」：duplicate turn end event reports once |
| 2 | `BackgroundNoticeReportTest` | `test_notice_inserted_into_task_turn_reports_once` | 覆盖「A class whose instances are single test cases」：notice inserted into task turn reports once |
| 3 | `BackgroundNoticeReportTest` | `test_notice_only_turn_does_not_complete_parent_again` | 覆盖「A class whose instances are single test cases」：notice only turn does not complete parent again |
| 4 | `BatchStoreTest` | `test_batch_file_is_capped_and_isolated_by_parent` | 覆盖「A class whose instances are single test cases」：batch file is capped and isolated by parent |
| 5 | `ManagerTest` | `test_busy_timing_is_derived_from_current_run_and_omitted_when_idle` | 覆盖「A class whose instances are single test cases」：busy timing is derived from current run and omitted when idle |
| 6 | `ManagerTest` | `test_child_can_send_to_parent_with_source` | 覆盖「A class whose instances are single test cases」：child can send to parent with source |
| 7 | `ManagerTest` | `test_child_turn_end_notifies_parent` | 覆盖「A class whose instances are single test cases」：child turn end notifies parent |
| 8 | `ManagerTest` | `test_create_starts_turn_and_uses_child_store` | 覆盖「A class whose instances are single test cases」：create starts turn and uses child store |
| 9 | `ManagerTest` | `test_insert_send_marks_queue_item` | 覆盖「A class whose instances are single test cases」：insert send marks queue item |
| 10 | `ManagerTest` | `test_label_required_and_batch_scope` | 覆盖「A class whose instances are single test cases」：label required and batch scope |
| 11 | `ManagerTest` | `test_parent_send_and_permissions` | 覆盖「A class whose instances are single test cases」：parent send and permissions |
| 12 | `ManagerTest` | `test_restart_restores_idle_children` | 覆盖「A class whose instances are single test cases」：restart restores idle children |
| 13 | `ManagerTest` | `test_system_prompt_uses_role_tool_view` | 覆盖「A class whose instances are single test cases」：system prompt uses role tool view |
| 14 | `ManagerTest` | `test_tool_schema_and_list` | 覆盖「A class whose instances are single test cases」：tool schema and list |
| 15 | `RegistryVisibilityTest` | `test_plugin_can_hide_tool_from_subagent` | 覆盖「A class whose instances are single test cases」：plugin can hide tool from subagent |
| 16 | `RepositoryBoundaryTest` | `test_batch_files_reject_invalid_ids_and_corrupt_entries` | 覆盖「A class whose instances are single test cases」：batch files reject invalid ids and corrupt entries |
| 17 | `RepositoryBoundaryTest` | `test_explicit_batch_history_and_invalid_boundaries` | 覆盖「A class whose instances are single test cases」：explicit batch history and invalid boundaries |
| 18 | `RepositoryBoundaryTest` | `test_failed_seed_removes_new_empty_batch` | 覆盖「A class whose instances are single test cases」：failed seed removes new empty batch |
| 19 | `SeedTest` | `test_fork_keeps_only_completed_turn` | 覆盖「A class whose instances are single test cases」：fork keeps only completed turn |
| 20 | `SeedTest` | `test_fresh_seed_has_only_created_marker` | 覆盖「A class whose instances are single test cases」：fresh seed has only created marker |
| 21 | `SessionStorePathTest` | `test_child_store_shares_sequence_and_separate_path` | 覆盖「A class whose instances are single test cases」：child store shares sequence and separate path |

## test_task_tools.py

共 28 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ApprovalConfirmTest` | `test_rejects_blank_or_forged_id` | 覆盖「公共夹具：临时目录 + 独立 LiveState + 装配 app；经管道唯一入口调用」：rejects blank or forged id |
| 2 | `ApprovalConfirmTest` | `test_suspend_is_remembered_on_the_session` | 挂起信封进会话上下文，回合结束只清待审批，不清已签发的通行证。 |
| 3 | `ApprovalConfirmTest` | `test_suspends_with_approval_envelope` | 覆盖「公共夹具：临时目录 + 独立 LiveState + 装配 app；经管道唯一入口调用」：suspends with approval envelope |
| 4 | `ModeGateTest` | `test_execute_requires_todo` | 覆盖「公共夹具：临时目录 + 独立 LiveState + 装配 app；经管道唯一入口调用」：execute requires todo |
| 5 | `ModeGateTest` | `test_plan_blocks_commands` | 覆盖「公共夹具：临时目录 + 独立 LiveState + 装配 app；经管道唯一入口调用」：plan blocks commands |
| 6 | `ModeGateTest` | `test_plan_blocks_commit` | 覆盖「公共夹具：临时目录 + 独立 LiveState + 装配 app；经管道唯一入口调用」：plan blocks commit |
| 7 | `RunTypeTest` | `test_auto_clears_override` | 覆盖「公共夹具：临时目录 + 独立 LiveState + 装配 app；经管道唯一入口调用」：auto clears override |
| 8 | `RunTypeTest` | `test_invalid_value_is_rejected` | 非法 run_type 不能被当成查询；否则模型会误以为切换成功。 |
| 9 | `RunTypeTest` | `test_query_default_auto` | 覆盖「公共夹具：临时目录 + 独立 LiveState + 装配 app；经管道唯一入口调用」：query default auto |
| 10 | `RunTypeTest` | `test_requires_session_scope` | 覆盖「公共夹具：临时目录 + 独立 LiveState + 装配 app；经管道唯一入口调用」：requires session scope |
| 11 | `RunTypeTest` | `test_switch_and_query` | 覆盖「公共夹具：临时目录 + 独立 LiveState + 装配 app；经管道唯一入口调用」：switch and query |
| 12 | `SessionScopeTest` | `test_scope_set_and_restored` | 覆盖「公共夹具：临时目录 + 独立 LiveState + 装配 app；经管道唯一入口调用」：scope set and restored |
| 13 | `TaskGoalTest` | `test_goal_round_limit_default_and_cap` | 覆盖「公共夹具：临时目录 + 独立 LiveState + 装配 app；经管道唯一入口调用」：goal round limit default and cap |
| 14 | `TaskGoalTest` | `test_goal_shapes` | 目标工具：建 / 查 / 改 / 暂停 / 恢复 / 达成 / 删，以及触发文案的语义。 |
| 15 | `TaskGoalTest` | `test_resume_creates_missing_goal_from_text` | 覆盖「公共夹具：临时目录 + 独立 LiveState + 装配 app；经管道唯一入口调用」：resume creates missing goal from text |
| 16 | `TaskGoalTest` | `test_resume_replaces_existing_goal_text` | 覆盖「公共夹具：临时目录 + 独立 LiveState + 装配 app；经管道唯一入口调用」：resume replaces existing goal text |
| 17 | `TodoListTest` | `test_add_remove_replace` | 覆盖「公共夹具：临时目录 + 独立 LiveState + 装配 app；经管道唯一入口调用」：add remove replace |
| 18 | `TodoListTest` | `test_check_uncheck_and_bounds` | 覆盖「公共夹具：临时目录 + 独立 LiveState + 装配 app；经管道唯一入口调用」：check uncheck and bounds |
| 19 | `TodoListTest` | `test_create_and_shape` | 覆盖「公共夹具：临时目录 + 独立 LiveState + 装配 app；经管道唯一入口调用」：create and shape |
| 20 | `TodoListTest` | `test_create_replaces_and_validates` | 覆盖「公共夹具：临时目录 + 独立 LiveState + 装配 app；经管道唯一入口调用」：create replaces and validates |
| 21 | `TodoListTest` | `test_no_list_unknown_and_query_close` | 覆盖「公共夹具：临时目录 + 独立 LiveState + 装配 app；经管道唯一入口调用」：no list unknown and query close |
| 22 | `TodoListTest` | `test_persistence_reload` | 覆盖「公共夹具：临时目录 + 独立 LiveState + 装配 app；经管道唯一入口调用」：persistence reload |
| 23 | `TodoListTest` | `test_persistence_tolerance_and_cid_defense` | 覆盖「公共夹具：临时目录 + 独立 LiveState + 装配 app；经管道唯一入口调用」：persistence tolerance and cid defense |
| 24 | `UserConfirmTest` | `test_confirm_backfill_is_not_a_tool_parameter` | 覆盖「公共夹具：临时目录 + 独立 LiveState + 装配 app；经管道唯一入口调用」：confirm backfill is not a tool parameter |
| 25 | `UserConfirmTest` | `test_envelope_still_works_without_tty` | 无 TTY 时不给 interactive，必须照常返回待确认信封（宿主 UI 负责交互）。 |
| 26 | `UserConfirmTest` | `test_interactive_flag_is_rejected` | interactive 不是公开工具参数，不得静默穿透到工具实现。 |
| 27 | `UserConfirmTest` | `test_pending_envelope` | 覆盖「公共夹具：临时目录 + 独立 LiveState + 装配 app；经管道唯一入口调用」：pending envelope |
| 28 | `UserConfirmTest` | `test_validations` | 覆盖「公共夹具：临时目录 + 独立 LiveState + 装配 app；经管道唯一入口调用」：validations |

## test_theme_style_plugin.py

共 4 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ThemeStylePluginTest` | `test_boot_script_separate_from_core` | 覆盖「A class whose instances are single test cases」：boot script separate from core |
| 2 | `ThemeStylePluginTest` | `test_fragment_declares_setting_and_style_route` | 设置条目与 `GET style` 路由都由片段声明，且归 theme_style。 |
| 3 | `ThemeStylePluginTest` | `test_host_catalog_includes_plugin_item` | 覆盖「A class whose instances are single test cases」：host catalog includes plugin item |
| 4 | `ThemeStylePluginTest` | `test_style_assets_and_theme_lists` | 覆盖「A class whose instances are single test cases」：style assets and theme lists |

## test_thread_context.py

共 1 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ThreadContextTest` | `test_thread_inherits_execution_snapshot` | 覆盖「A class whose instances are single test cases」：thread inherits execution snapshot |

## test_todo_context_prompt.py

共 23 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ContextLayoutTest` | `test_budget_is_used_for_pct` | 给了预算就按预算算百分比——这样上下文条才反映"还剩多少空间"。 |
| 2 | `ContextLayoutTest` | `test_budget_never_below_used` | 预算小于已用时按已用算——各段之和不得超过 100%。 |
| 3 | `ContextLayoutTest` | `test_chunks_plus_remainder` | 覆盖「上下文分段」：chunks plus remainder |
| 4 | `ContextLayoutTest` | `test_counts_present` | 覆盖「上下文分段」：counts present |
| 5 | `ContextLayoutTest` | `test_labels_are_chinese_names` | 覆盖「上下文分段」：labels are chinese names |
| 6 | `ContextLayoutTest` | `test_pct_sums_to_100` | 覆盖「上下文分段」：pct sums to 100 |
| 7 | `RuntimeTailTodoProgressTest` | `test_mode_note_contains_latest_progress` | 覆盖「运行态尾部每次求值都读最新 Todo 进度」：mode note contains latest progress |
| 8 | `RuntimeTailTodoProgressTest` | `test_no_todo_omits_todo_note` | 覆盖「运行态尾部每次求值都读最新 Todo 进度」：no todo omits todo note |
| 9 | `SystemPromptTest` | `test_blank_explicit_falls_back` | 覆盖「基础系统提示词」：blank explicit falls back |
| 10 | `SystemPromptTest` | `test_coding_and_tooling_disciplines_present` | 系统提示必须含「改前必读」/「大文件局部读」/「失败处理」等纪律条目。 |
| 11 | `SystemPromptTest` | `test_explicit_prompt_wins` | 覆盖「基础系统提示词」：explicit prompt wins |
| 12 | `SystemPromptTest` | `test_mode_section_differs` | 覆盖「基础系统提示词」：mode section differs |
| 13 | `SystemPromptTest` | `test_non_empty_by_default` | 系统提示不得为空——空提示让模型只凭 schema 猜纪律。 |
| 14 | `SystemPromptTest` | `test_preview_write_tools_line_tracks_registry` | 预览写类名单随 registry 增减，不手写固定串。 |
| 15 | `SystemPromptTest` | `test_tool_summary_absent_from_prompt_by_default` | 工具清单走请求的 tools 字段；系统提示默认不再重复一份。 |
| 16 | `SystemPromptTest` | `test_tool_summary_opt_in_restores_the_section` | 开关打开时按 registry 拼回工具速查，构建逻辑本身不受影响。 |
| 17 | `SystemPromptTest` | `test_tool_summary_propagates_registry_errors` | 覆盖「基础系统提示词」：tool summary propagates registry errors |
| 18 | `SystemPromptTest` | `test_tool_summary_shape` | 覆盖「基础系统提示词」：tool summary shape |
| 19 | `SystemPromptTest` | `test_unknown_mode_falls_back_to_auto` | 覆盖「基础系统提示词」：unknown mode falls back to auto |
| 20 | `TodoProgressTest` | `test_check_then_all_done` | 覆盖「清单进度字段」：check then all done |
| 21 | `TodoProgressTest` | `test_close_has_no_items` | 关闭清单只回 `{close: True}`——前端据此隐藏并清未读。 |
| 22 | `TodoProgressTest` | `test_create_reports_progress` | 覆盖「清单进度字段」：create reports progress |
| 23 | `TodoProgressTest` | `test_uncheck_revokes_all_done` | 覆盖「清单进度字段」：uncheck revokes all done |

## test_tool_arguments.py

共 5 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ToolArgumentContractTest` | `test_business_failure_does_not_double_wrap_ok` | 覆盖「A class whose instances are single test cases」：business failure does not double wrap ok |
| 2 | `ToolArgumentContractTest` | `test_declared_arguments_still_work` | 覆盖「A class whose instances are single test cases」：declared arguments still work |
| 3 | `ToolArgumentContractTest` | `test_empty_schema_rejects_every_argument` | 覆盖「A class whose instances are single test cases」：empty schema rejects every argument |
| 4 | `ToolArgumentContractTest` | `test_session_create_has_one_name_parameter` | 覆盖「A class whose instances are single test cases」：session create has one name parameter |
| 5 | `ToolArgumentContractTest` | `test_unknown_aliases_are_rejected_before_execution` | 覆盖「A class whose instances are single test cases」：unknown aliases are rejected before execution |

## test_tool_pairing.py

共 15 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `EnsureToolPairsTest` | `test_duplicate_declaration_is_left_alone` | 同一 ID 的两次调用分别配对，已有的相邻结果留给当前调用。 |
| 2 | `EnsureToolPairsTest` | `test_empty_call_id_is_left_alone` | 空 id 不在这里派生：适配器解析入口已经排除这种形状。 |
| 3 | `EnsureToolPairsTest` | `test_empty_input` | 空序列返回空。 |
| 4 | `EnsureToolPairsTest` | `test_extra_result_is_orphan_and_late_result_moves_to_its_call` | 迟到的真实结果移到调用旁，多出来的无主结果从请求投影移除。 |
| 5 | `EnsureToolPairsTest` | `test_idempotent` | 对输出再修补一次不再变动。 |
| 6 | `EnsureToolPairsTest` | `test_input_is_not_mutated` | 修补不修改入参。 |
| 7 | `EnsureToolPairsTest` | `test_missing_result_gets_placeholder` | 声明了两个 id 只回来一个：缺的那个紧跟声明补占位。 |
| 8 | `EnsureToolPairsTest` | `test_multiple_missing_results_all_filled` | 三个 id 只回来一个：另外两个都补占位，不丢任何一条。 |
| 9 | `EnsureToolPairsTest` | `test_no_existing_message_is_dropped` | 除孤儿外，已有消息一条都不丢，且顺序不变。 |
| 10 | `EnsureToolPairsTest` | `test_orphan_result_is_dropped` | 没有任何 assistant 声明过的 tool 消息：删掉，不补合成声明。 |
| 11 | `EnsureToolPairsTest` | `test_placeholder_does_not_explain_turn` | 补位只说调用没结果，不解释回合怎么结束。 |
| 12 | `EnsureToolPairsTest` | `test_placeholder_is_brief_and_impersonal` | 补位文案给模型看：第三人称指用户，不得用「你」；且保持短句。 |
| 13 | `EnsureToolPairsTest` | `test_placeholder_text_ends_without_full_stop` | 三档文案一律不加句号。 |
| 14 | `EnsureToolPairsTest` | `test_placeholder_text_follows_reason` | 补位文案按成因分档：挂起、中断、未知三套，不合用一句。 |
| 15 | `EnsureToolPairsTest` | `test_well_formed_sequence_is_untouched` | 已经成对的序列原样返回。 |

## test_tool_pipeline_slot.py

共 1 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ToolPipelineSlotTest` | `test_replace_pipeline` | 覆盖「A class whose instances are single test cases」：replace pipeline |

## test_tool_registry.py

共 17 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ToolDisplayDeclarationTest` | `test_defaults_are_empty` | 覆盖「工具自带展示信息（label / icon）：界面不维护工具名表」：defaults are empty |
| 2 | `ToolDisplayDeclarationTest` | `test_display_list_shape` | 覆盖「工具自带展示信息（label / icon）：界面不维护工具名表」：display list shape |
| 3 | `ToolDisplayDeclarationTest` | `test_plugin_carries_display_fields` | 覆盖「工具自带展示信息（label / icon）：界面不维护工具名表」：plugin carries display fields |
| 4 | `ToolRegistryTest` | `test_builtin_echo_integrates` | 内置 echo 样板与注册表集成。 |
| 5 | `ToolRegistryTest` | `test_dispose_all_clears_everything` | dispose_all 清空全部；旧句柄仍幂等。 |
| 6 | `ToolRegistryTest` | `test_dispose_all_empty_ok` | 无注册时 dispose_all 无操作。 |
| 7 | `ToolRegistryTest` | `test_disposer_idempotent_and_reregister` | disposer 幂等；注销后同名可再注册。 |
| 8 | `ToolRegistryTest` | `test_disposer_removes_plugin` | disposer 调用后插件被注销。 |
| 9 | `ToolRegistryTest` | `test_execute_contract` | execute 返回裸值（管道负责包装信封）。 |
| 10 | `ToolRegistryTest` | `test_get_missing_returns_none` | 未注册解析返回 None（管道转为"未知工具"回灌）。 |
| 11 | `ToolRegistryTest` | `test_parallel_safe_predeclared` | parallel_safe 可声明并随声明导出。 |
| 12 | `ToolRegistryTest` | `test_register_and_get` | 注册后可解析回同一实例。 |
| 13 | `ToolRegistryTest` | `test_register_duplicate_rejected` | 重复注册被拒。 |
| 14 | `ToolRegistryTest` | `test_register_empty_name_rejected` | 空名称注册被拒。 |
| 15 | `ToolRegistryTest` | `test_register_non_callable_execute_rejected` | execute 不可调用注册被拒。 |
| 16 | `ToolRegistryTest` | `test_register_non_dict_parameters_rejected` | parameters 非 dict 注册被拒。 |
| 17 | `ToolRegistryTest` | `test_schemas_sorted_and_snapshot` | 声明导出：按名称排序、含 parallel_safe、快照与实例解耦。 |

## test_tool_resume.py

共 3 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ToolResumeTest` | `test_rejects_missing_or_mismatched_pending` | 覆盖「A class whose instances are single test cases」：rejects missing or mismatched pending |
| 2 | `ToolResumeTest` | `test_submit_failure_restores_pending` | 覆盖「A class whose instances are single test cases」：submit failure restores pending |
| 3 | `ToolResumeTest` | `test_submits_resume_and_clears_pending` | 覆盖「A class whose instances are single test cases」：submits resume and clears pending |

## test_tool_session_gate.py

共 1 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ToolSessionGateTest` | `test_execute_fills_session_gate` | 覆盖「经 ToolPort 执行时，工具所见 gate 与会话注册表一致」：execute fills session gate |

## test_top_level_services.py

共 2 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `AppServicesTest` | `test_missing_service_reports_assembly_hint` | 覆盖「A class whose instances are single test cases」：missing service reports assembly hint |
| 2 | `ConfigSchemaTest` | `test_unknown_section_is_empty` | 覆盖「A class whose instances are single test cases」：unknown section is empty |

## test_tts_config.py

共 19 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `EngineFallbackTest` | `test_empty_engine_uses_default` | 覆盖「A class whose instances are single test cases」：empty engine uses default |
| 2 | `EngineFallbackTest` | `test_engine_is_case_insensitive` | 覆盖「A class whose instances are single test cases」：engine is case insensitive |
| 3 | `EngineFallbackTest` | `test_unknown_engine_falls_back_with_warning` | 覆盖「A class whose instances are single test cases」：unknown engine falls back with warning |
| 4 | `LimitsFallbackTest` | `test_cfg_scale_decimal_is_accepted` | 覆盖「A class whose instances are single test cases」：cfg scale decimal is accepted |
| 5 | `LimitsFallbackTest` | `test_cfg_scale_out_of_range` | 覆盖「A class whose instances are single test cases」：cfg scale out of range |
| 6 | `LimitsFallbackTest` | `test_empty_values_use_defaults_silently` | 覆盖「A class whose instances are single test cases」：empty values use defaults silently |
| 7 | `LimitsFallbackTest` | `test_negative_idle_is_clamped_to_zero` | 覆盖「A class whose instances are single test cases」：negative idle is clamped to zero |
| 8 | `LimitsFallbackTest` | `test_port_out_of_range` | 覆盖「A class whose instances are single test cases」：port out of range |
| 9 | `LimitsFallbackTest` | `test_unknown_speed_key_is_ignored` | 语速已不归 tts 管：旧配置里残留 speed 不应报错，也不应生效。 |
| 10 | `MiscTest` | `test_broken_file_raises_config_error` | 覆盖「A class whose instances are single test cases」：broken file raises config error |
| 11 | `MiscTest` | `test_defaults_match_module_constants` | 覆盖「A class whose instances are single test cases」：defaults match module constants |
| 12 | `MiscTest` | `test_empty_edge_voice_falls_back` | 覆盖「A class whose instances are single test cases」：empty edge voice falls back |
| 13 | `MiscTest` | `test_missing_file_uses_defaults` | 覆盖「A class whose instances are single test cases」：missing file uses defaults |
| 14 | `ModelFallbackTest` | `test_known_model_is_kept` | 覆盖「A class whose instances are single test cases」：known model is kept |
| 15 | `ModelFallbackTest` | `test_unregistered_model_falls_back_with_warning` | 覆盖「A class whose instances are single test cases」：unregistered model falls back with warning |
| 16 | `SamplingTest` | `test_decimal_temperature_is_accepted` | 覆盖「A class whose instances are single test cases」：decimal temperature is accepted |
| 17 | `SamplingTest` | `test_defaults_match_model_values` | 采样默认值跟模型自带值一致：压低会连情绪起伏一起抹平，不作为稳定音色的手段。 |
| 18 | `SamplingTest` | `test_out_of_range_falls_back` | 覆盖「A class whose instances are single test cases」：out of range falls back |
| 19 | `SamplingTest` | `test_zero_keeps_model_default` | 覆盖「A class whose instances are single test cases」：zero keeps model default |

## test_tts_degraded.py

共 7 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `StatusTest` | `test_degraded_is_visible` | 覆盖「A class whose instances are single test cases」：degraded is visible |
| 2 | `StatusTest` | `test_edge_engine_has_no_hint` | 覆盖「A class whose instances are single test cases」：edge engine has no hint |
| 3 | `StatusTest` | `test_engine_is_configured_not_active` | engine 必须是配置值；实际在用的放 active_engine。 |
| 4 | `StatusTest` | `test_healthy_engine_has_no_hint` | 覆盖「A class whose instances are single test cases」：healthy engine has no hint |
| 5 | `UnavailableProviderTest` | `test_capabilities_are_all_off` | 覆盖「A class whose instances are single test cases」：capabilities are all off |
| 6 | `UnavailableProviderTest` | `test_raises_with_install_hint` | 覆盖「A class whose instances are single test cases」：raises with install hint |
| 7 | `UnavailableProviderTest` | `test_release_and_dispose_are_safe` | 覆盖「A class whose instances are single test cases」：release and dispose are safe |

## test_tts_endpoints.py

共 10 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `EngineUnavailableTest` | `test_list_is_503` | 覆盖「A class whose instances are single test cases」：list is 503 |
| 2 | `EngineUnavailableTest` | `test_preview_is_503` | 覆盖「A class whose instances are single test cases」：preview is 503 |
| 3 | `EngineUnavailableTest` | `test_save_is_503` | 覆盖「A class whose instances are single test cases」：save is 503 |
| 4 | `ErrorMappingTest` | `test_current_value_error_is_400` | 覆盖「A class whose instances are single test cases」：current value error is 400 |
| 5 | `ErrorMappingTest` | `test_delete_value_error_is_400` | 覆盖「A class whose instances are single test cases」：delete value error is 400 |
| 6 | `ErrorMappingTest` | `test_list_value_error_is_400` | 覆盖「A class whose instances are single test cases」：list value error is 400 |
| 7 | `ErrorMappingTest` | `test_options_ok` | 覆盖「A class whose instances are single test cases」：options ok |
| 8 | `ErrorMappingTest` | `test_preview_value_error_is_400` | 覆盖「A class whose instances are single test cases」：preview value error is 400 |
| 9 | `ErrorMappingTest` | `test_save_value_error_is_400` | 覆盖「A class whose instances are single test cases」：save value error is 400 |
| 10 | `NoLabTest` | `test_network_engine_returns_400` | 覆盖「A class whose instances are single test cases」：network engine returns 400 |

## test_tts_guidance.py

共 10 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `AssemblyTest` | `test_closed_fallback_keeps_local_engine` | 覆盖「A class whose instances are single test cases」：closed fallback keeps local engine |
| 2 | `AssemblyTest` | `test_open_fallback_degrades_to_edge` | 覆盖「A class whose instances are single test cases」：open fallback degrades to edge |
| 3 | `PassThroughTest` | `test_empty_hint_falls_back_to_neutral_line` | 覆盖「A class whose instances are single test cases」：empty hint falls back to neutral line |
| 4 | `PassThroughTest` | `test_message_is_passed_through_verbatim` | 覆盖「A class whose instances are single test cases」：message is passed through verbatim |
| 5 | `PassThroughTest` | `test_status_error_does_not_break_reporting` | 覆盖「A class whose instances are single test cases」：status error does not break reporting |
| 6 | `TtsHintTest` | `test_hint_assigns_who_acts` | 每条路都要写清谁动手，不能只说「打开开关」。 |
| 7 | `TtsHintTest` | `test_hint_empty_when_local_ready` | 覆盖「A class whose instances are single test cases」：hint empty when local ready |
| 8 | `TtsHintTest` | `test_hint_names_skill_when_local_missing` | 覆盖「A class whose instances are single test cases」：hint names skill when local missing |
| 9 | `TtsHintTest` | `test_hint_offers_edge_fallback` | 覆盖「A class whose instances are single test cases」：hint offers edge fallback |
| 10 | `TtsHintTest` | `test_hint_orders_user_confirm` | 只提一句不够：必须明写先调 user_confirm 征得同意。 |

## test_tts_pinyin.py

共 2 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `PolyphoneTest` | `test_hang_and_zhong` | 覆盖「A class whose instances are single test cases」：hang and zhong |
| 2 | `PolyphoneTest` | `test_idempotent_on_plain_text` | 覆盖「A class whose instances are single test cases」：idempotent on plain text |

## test_tts_provider.py

共 17 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `CapabilitiesTest` | `test_breeze_supports_instruction_and_cfg` | 覆盖「A class whose instances are single test cases」：breeze supports instruction and cfg |
| 2 | `CapabilitiesTest` | `test_edge_ignores_instruction_and_needs_pinyin` | 覆盖「A class whose instances are single test cases」：edge ignores instruction and needs pinyin |
| 3 | `CapabilitiesTest` | `test_edge_ignores_upstream_voice` | 覆盖「A class whose instances are single test cases」：edge ignores upstream voice |
| 4 | `EdgeSynthesisTest` | `test_empty_audio` | 覆盖「Edge 引擎走假 edge_tts 模块，验证合成成功、缺依赖、空音频与超时」：empty audio |
| 5 | `EdgeSynthesisTest` | `test_missing_dependency` | 覆盖「Edge 引擎走假 edge_tts 模块，验证合成成功、缺依赖、空音频与超时」：missing dependency |
| 6 | `EdgeSynthesisTest` | `test_pinyin_is_applied_before_synthesis` | 覆盖「Edge 引擎走假 edge_tts 模块，验证合成成功、缺依赖、空音频与超时」：pinyin is applied before synthesis |
| 7 | `EdgeSynthesisTest` | `test_synthesize_uses_configured_voice` | 覆盖「Edge 引擎走假 edge_tts 模块，验证合成成功、缺依赖、空音频与超时」：synthesize uses configured voice |
| 8 | `EdgeSynthesisTest` | `test_timeout` | 覆盖「Edge 引擎走假 edge_tts 模块，验证合成成功、缺依赖、空音频与超时」：timeout |
| 9 | `InstructionTest` | `test_default_desc_used_when_upstream_silent` | 覆盖「A class whose instances are single test cases」：default desc used when upstream silent |
| 10 | `InstructionTest` | `test_empty_emotion_is_skipped` | 覆盖「A class whose instances are single test cases」：empty emotion is skipped |
| 11 | `InstructionTest` | `test_explicit_instruction_wins` | 覆盖「A class whose instances are single test cases」：explicit instruction wins |
| 12 | `InstructionTest` | `test_speed_never_enters_instruction` | 实测该引擎不响应语速描述（要求快反而慢 17%），所以不拼进指令。 |
| 13 | `InstructionTest` | `test_upstream_voice_overrides_default_desc` | 覆盖「A class whose instances are single test cases」：upstream voice overrides default desc |
| 14 | `InstructionTest` | `test_voice_id_drops_voice_description` | 有参考音色时说话人已定死，再拼音色描述会跟参考音色打架。 |
| 15 | `InstructionTest` | `test_voice_id_keeps_emotion` | 覆盖「A class whose instances are single test cases」：voice id keeps emotion |
| 16 | `TextGuardTest` | `test_rejects_empty_text` | 覆盖「A class whose instances are single test cases」：rejects empty text |
| 17 | `TextGuardTest` | `test_rejects_overlong_segment` | 覆盖「A class whose instances are single test cases」：rejects overlong segment |

## test_tts_provider_errors.py

共 6 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `HttpErrorMappingTest` | `test_bad_request_is_synthesis_error` | 覆盖「A class whose instances are single test cases」：bad request is synthesis error |
| 2 | `HttpErrorMappingTest` | `test_busy_is_engine_unavailable` | 覆盖「A class whose instances are single test cases」：busy is engine unavailable |
| 3 | `HttpErrorMappingTest` | `test_error_message_keeps_detail` | 覆盖「A class whose instances are single test cases」：error message keeps detail |
| 4 | `HttpErrorMappingTest` | `test_missing_model_is_synthesis_error` | 覆盖「A class whose instances are single test cases」：missing model is synthesis error |
| 5 | `HttpErrorMappingTest` | `test_service_down_is_engine_unavailable` | 覆盖「A class whose instances are single test cases」：service down is engine unavailable |
| 6 | `HttpErrorMappingTest` | `test_throttled_is_engine_unavailable` | 覆盖「A class whose instances are single test cases」：throttled is engine unavailable |

## test_tts_schema.py

共 15 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ComposeTest` | `test_blank_value_rejected` | 覆盖「A class whose instances are single test cases」：blank value rejected |
| 2 | `ComposeTest` | `test_compose_keeps_under_length_limit` | 指令不能无限制堆砌；当前最长（御姐类）约 321 字符，上限抬到 340。 |
| 3 | `ComposeTest` | `test_compose_structure` | 指令形状：must be…definitely not…，且五个维度都在。 |
| 4 | `ComposeTest` | `test_instruction_is_english` | 英文对音色的控制明显强于中文，指令不许退回中文。 |
| 5 | `ComposeTest` | `test_missing_dimension_rejected` | 覆盖「A class whose instances are single test cases」：missing dimension rejected |
| 6 | `ComposeTest` | `test_same_dims_always_same_text` | 覆盖「A class whose instances are single test cases」：same dims always same text |
| 7 | `ComposeTest` | `test_unknown_value_rejected` | 覆盖「A class whose instances are single test cases」：unknown value rejected |
| 8 | `DescribeTest` | `test_describe_covers_all_dimensions` | 覆盖「A class whose instances are single test cases」：describe covers all dimensions |
| 9 | `DescribeTest` | `test_describe_is_chinese_only` | 给界面看的描述必须是中文，不能泄露英文指令。 |
| 10 | `OptionsTest` | `test_each_dimension_has_options` | 覆盖「A class whose instances are single test cases」：each dimension has options |
| 11 | `OptionsTest` | `test_payload_matches_dimensions` | 覆盖「A class whose instances are single test cases」：payload matches dimensions |
| 12 | `PresetTest` | `test_every_preset_composes` | 覆盖「A class whose instances are single test cases」：every preset composes |
| 13 | `PresetTest` | `test_preset_ids_are_valid_voice_ids` | 覆盖「A class whose instances are single test cases」：preset ids are valid voice ids |
| 14 | `PresetTest` | `test_preset_ids_unique` | 覆盖「A class whose instances are single test cases」：preset ids unique |
| 15 | `VoiceIdTest` | `test_regex_accepts_and_rejects` | 覆盖「A class whose instances are single test cases」：regex accepts and rejects |

## test_tts_service.py

共 7 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `FallbackTest` | `test_engine_unavailable_falls_back` | 覆盖「A class whose instances are single test cases」：engine unavailable falls back |
| 2 | `FallbackTest` | `test_fallback_disabled_keeps_error` | 覆盖「A class whose instances are single test cases」：fallback disabled keeps error |
| 3 | `FallbackTest` | `test_ready_true_when_either_side_works` | 覆盖「A class whose instances are single test cases」：ready true when either side works |
| 4 | `FallbackTest` | `test_synthesis_error_does_not_fall_back` | 覆盖「A class whose instances are single test cases」：synthesis error does not fall back |
| 5 | `StatusTest` | `test_status_exposes_engine_and_capabilities` | 覆盖「A class whose instances are single test cases」：status exposes engine and capabilities |
| 6 | `SupervisorTest` | `test_idle_release_without_process_is_noop` | 覆盖「A class whose instances are single test cases」：idle release without process is noop |
| 7 | `SupervisorTest` | `test_missing_files_are_reported_before_spawn` | 覆盖「A class whose instances are single test cases」：missing files are reported before spawn |

## test_tts_single_source.py

共 8 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ProviderFieldsTest` | `test_configured_values_reach_engine` | 覆盖「请求不带采样参数时，真正发出去的必须就是配置值」：configured values reach engine |
| 2 | `ProviderFieldsTest` | `test_request_override_wins` | 覆盖「请求不带采样参数时，真正发出去的必须就是配置值」：request override wins |
| 3 | `ProviderFieldsTest` | `test_sampling_parameters_are_required` | 覆盖「请求不带采样参数时，真正发出去的必须就是配置值」：sampling parameters are required |
| 4 | `RequestDefaultTest` | `test_explicit_one_still_means_guidance_off` | 覆盖「A class whose instances are single test cases」：explicit one still means guidance off |
| 5 | `RequestDefaultTest` | `test_unset_means_take_provider_value` | 覆盖「A class whose instances are single test cases」：unset means take provider value |
| 6 | `SchemaSourceTest` | `test_base_params_come_from_config` | 覆盖「A class whose instances are single test cases」：base params come from config |
| 7 | `SchemaSourceTest` | `test_limits_come_from_config` | 覆盖「A class whose instances are single test cases」：limits come from config |
| 8 | `SettingsSchemaTest` | `test_no_default_literals` | 覆盖「A class whose instances are single test cases」：no default literals |

## test_tts_voice_lab_config.py

共 4 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `AppendConfigKeyTest` | `test_existing_keys_survive` | 覆盖「A class whose instances are single test cases」：existing keys survive |
| 2 | `AppendConfigKeyTest` | `test_key_goes_before_next_section` | 覆盖「A class whose instances are single test cases」：key goes before next section |
| 3 | `AppendConfigKeyTest` | `test_missing_key_is_appended_at_section_end` | 覆盖「A class whose instances are single test cases」：missing key is appended at section end |
| 4 | `AppendConfigKeyTest` | `test_missing_section_is_created` | 覆盖「A class whose instances are single test cases」：missing section is created |

## test_ui_registry.py

共 7 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `UiRegistryTest` | `test_drop_owner_removes_item` | 覆盖「A class whose instances are single test cases」：drop owner removes item |
| 2 | `UiRegistryTest` | `test_duplicate_without_replace_rejected` | 覆盖「A class whose instances are single test cases」：duplicate without replace rejected |
| 3 | `UiRegistryTest` | `test_editable_declaration_requires_boolean` | 覆盖「A class whose instances are single test cases」：editable declaration requires boolean |
| 4 | `UiRegistryTest` | `test_invalid_renderer_declaration_rejected` | 覆盖「A class whose instances are single test cases」：invalid renderer declaration rejected |
| 5 | `UiRegistryTest` | `test_item_replace_and_restore` | 覆盖「A class whose instances are single test cases」：item replace and restore |
| 6 | `UiRegistryTest` | `test_pending_item_flushes_when_parent_registered` | 覆盖「A class whose instances are single test cases」：pending item flushes when parent registered |
| 7 | `UiRegistryTest` | `test_renderer_declaration_is_unique_and_owned` | 覆盖「A class whose instances are single test cases」：renderer declaration is unique and owned |

## test_update.py

共 26 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ControllerTest` | `test_apply_without_state` | 覆盖「A class whose instances are single test cases」：apply without state |
| 2 | `ControllerTest` | `test_controller_disabled_and_guards` | 覆盖「A class whose instances are single test cases」：controller disabled and guards |
| 3 | `ControllerTest` | `test_controller_uses_root_version` | 覆盖「A class whose instances are single test cases」：controller uses root version |
| 4 | `ControllerTest` | `test_dev_checkout_disables_update` | 覆盖「A class whose instances are single test cases」：dev checkout disables update |
| 5 | `CoverageRootTest` | `test_apply_success_and_failure` | 覆盖「A class whose instances are single test cases」：apply success and failure |
| 6 | `CoverageRootTest` | `test_install_helpers` | 覆盖「A class whose instances are single test cases」：install helpers |
| 7 | `FileHashTest` | `test_sha256_file` | 覆盖「A class whose instances are single test cases」：sha256 file |
| 8 | `InstallLayoutTest` | `test_apply_staged_updates_root_and_keeps_backup` | 覆盖「A class whose instances are single test cases」：apply staged updates root and keeps backup |
| 9 | `InstallLayoutTest` | `test_locked_launcher_is_archived_then_replaced` | 覆盖「A class whose instances are single test cases」：locked launcher is archived then replaced |
| 10 | `InstallLayoutTest` | `test_merge_removes_deleted_key` | 覆盖「A class whose instances are single test cases」：merge removes deleted key |
| 11 | `InstallLayoutTest` | `test_nested_runtime_named_dir_is_backed_up` | 覆盖「A class whose instances are single test cases」：nested runtime named dir is backed up |
| 12 | `InstallLayoutTest` | `test_restore_backup` | 覆盖「A class whose instances are single test cases」：restore backup |
| 13 | `ManifestTest` | `test_bad_schema` | 覆盖「A class whose instances are single test cases」：bad schema |
| 14 | `ManifestTest` | `test_check_disabled_without_url` | 覆盖「A class whose instances are single test cases」：check disabled without url |
| 15 | `ManifestTest` | `test_parse_and_digest` | 覆盖「A class whose instances are single test cases」：parse and digest |
| 16 | `ManifestTest` | `test_stage_package_from_local_asset` | 覆盖「A class whose instances are single test cases」：stage package from local asset |
| 17 | `ManifestTest` | `test_zip_paths` | 覆盖「A class whose instances are single test cases」：zip paths |
| 18 | `PackagingBlacklistTest` | `test_blacklist_keeps_nested_plugin_data_but_drops_root_runtime` | 覆盖「A class whose instances are single test cases」：blacklist keeps nested plugin data but drops root runtime |
| 19 | `PluginConfigTest` | `test_local_secret_filter` | 覆盖「A class whose instances are single test cases」：local secret filter |
| 20 | `PluginConfigTest` | `test_recover_rolls_back_unhealthy_target` | 覆盖「A class whose instances are single test cases」：recover rolls back unhealthy target |
| 21 | `PluginConfigTest` | `test_sensitive_config_is_not_default_distribution` | 覆盖「A class whose instances are single test cases」：sensitive config is not default distribution |
| 22 | `PluginConfigTest` | `test_state_read_write` | 覆盖「A class whose instances are single test cases」：state read write |
| 23 | `PluginConfigTest` | `test_update_log_tail` | 覆盖「A class whose instances are single test cases」：update log tail |
| 24 | `VersionTest` | `test_invalid_version` | 覆盖「A class whose instances are single test cases」：invalid version |
| 25 | `VersionTest` | `test_prerelease_uses_semver_precedence` | 覆盖「A class whose instances are single test cases」：prerelease uses semver precedence |
| 26 | `VersionTest` | `test_semver_compare` | 覆盖「A class whose instances are single test cases」：semver compare |

## test_update_processes.py

共 3 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ProcessStopTest` | `test_removes_old_launcher_archives` | 覆盖「A class whose instances are single test cases」：removes old launcher archives |
| 2 | `ProcessStopTest` | `test_stops_archived_running_launcher` | 覆盖「A class whose instances are single test cases」：stops archived running launcher |
| 3 | `ProcessStopTest` | `test_stops_matching_running_executable` | 覆盖「A class whose instances are single test cases」：stops matching running executable |

## test_update_transaction.py

共 7 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `UpdateTransactionTest` | `test_bootstrap_does_not_finalize_delegated_request` | 覆盖「A class whose instances are single test cases」：bootstrap does not finalize delegated request |
| 2 | `UpdateTransactionTest` | `test_copy_failure_restores_old_files_and_records_terminal_state` | 覆盖「A class whose instances are single test cases」：copy failure restores old files and records terminal state |
| 3 | `UpdateTransactionTest` | `test_failed_rollback_keeps_request_and_staging` | 覆盖「A class whose instances are single test cases」：failed rollback keeps request and staging |
| 4 | `UpdateTransactionTest` | `test_new_sections_and_bom_keep_user_values` | 覆盖「A class whose instances are single test cases」：new sections and bom keep user values |
| 5 | `UpdateTransactionTest` | `test_recovery_does_not_accept_healthy_old_version` | 覆盖「A class whose instances are single test cases」：recovery does not accept healthy old version |
| 6 | `UpdateTransactionTest` | `test_recovery_keeps_switching_when_backup_is_missing` | 覆盖「A class whose instances are single test cases」：recovery keeps switching when backup is missing |
| 7 | `UpdateTransactionTest` | `test_upgrade_adds_plugin_section_and_cleans_once` | 覆盖「A class whose instances are single test cases」：upgrade adds plugin section and cleans once |

## test_usage_metrics.py

共 7 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `UiReadsTheOfficialFieldsTest` | `test_accumulators_only_add_official_values` | 覆盖「界面读的字段名与契约一致；命中率只用官方两个值算」：accumulators only add official values |
| 2 | `UiReadsTheOfficialFieldsTest` | `test_hit_rate_uses_only_the_official_pair` | 覆盖「界面读的字段名与契约一致；命中率只用官方两个值算」：hit rate uses only the official pair |
| 3 | `UiReadsTheOfficialFieldsTest` | `test_ui_reads_the_official_names` | 覆盖「界面读的字段名与契约一致；命中率只用官方两个值算」：ui reads the official names |
| 4 | `UsageFieldsAreOfficialTest` | `test_contract_lists_the_official_fields` | 覆盖「官方字段一路原样：事件 → 转发 → 界面读取」：contract lists the official fields |
| 5 | `UsageFieldsAreOfficialTest` | `test_outbound_forwards_them_unchanged` | 覆盖「官方字段一路原样：事件 → 转发 → 界面读取」：outbound forwards them unchanged |
| 6 | `UsageFieldsAreOfficialTest` | `test_unknown_extra_fields_are_dropped_not_invented` | 覆盖「官方字段一路原样：事件 → 转发 → 界面读取」：unknown extra fields are dropped not invented |
| 7 | `WindowComesFromKernelTest` | `test_pipeline_reports_the_configured_window` | 覆盖「用量环分母 = 内核给的模型窗口，不是写死的常量」：pipeline reports the configured window |

## test_version_stamp.py

共 4 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `VersionStampTest` | `test_frontend_has_two_unescaped_stamp_regexes` | 前端两处取时刻（建标题 / 补文件段）正则同形，且不得写成 `\\d`。 |
| 2 | `VersionStampTest` | `test_frontend_regex_matches_backend_directory_names` | 后端现造的版本目录名必须被前端正则命中，且取到的是时间那一段。 |
| 3 | `VersionStampTest` | `test_node_agrees_with_python` | 把 JS 那段真跑一遍，结果与 Python 侧一致（防止只改了注释没改代码）。 |
| 4 | `VersionStampTest` | `test_unparseable_ids_are_empty` | 覆盖「A class whose instances are single test cases」：unparseable ids are empty |

## test_visual_app_integration.py

共 1 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `VisualAppAssemblyTest` | `test_visual_plugin_is_loaded_with_kernel_hooks` | 覆盖「A class whose instances are single test cases」：visual plugin is loaded with kernel hooks |

## test_visual_context_integration.py

共 2 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ModelHookIntegrationTest` | `test_engine_keeps_plugin_request_id_in_pending` | 覆盖「A class whose instances are single test cases」：engine keeps plugin request id in pending |
| 2 | `ModelHookIntegrationTest` | `test_hook_output_enters_request_messages` | 覆盖「A class whose instances are single test cases」：hook output enters request messages |

## test_visual_operator.py

共 164 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ActToolTest` | `test_batch_find_and_click` | 覆盖「A class whose instances are single test cases」：batch find and click |
| 2 | `ActToolTest` | `test_batch_rejects_destructive_target` | 覆盖「A class whose instances are single test cases」：batch rejects destructive target |
| 3 | `ActToolTest` | `test_batch_resolves_prior_step_fields` | 覆盖「A class whose instances are single test cases」：batch resolves prior step fields |
| 4 | `ActToolTest` | `test_changed_expectation_uses_action_evidence` | 覆盖「A class whose instances are single test cases」：changed expectation uses action evidence |
| 5 | `ActToolTest` | `test_continue_requires_read_only_steps` | 覆盖「A class whose instances are single test cases」：continue requires read only steps |
| 6 | `AmbiguityNoteTest` | `test_hover_on_a_background_window_asks_for_activation` | 覆盖「同名窗口：回执必须说清选了谁、还有谁」：hover on a background window asks for activation |
| 7 | `AmbiguityNoteTest` | `test_matched_windows_are_spelled_out` | 覆盖「同名窗口：回执必须说清选了谁、还有谁」：matched windows are spelled out |
| 8 | `AmbiguityNoteTest` | `test_single_window_has_no_ambiguity_note` | 覆盖「同名窗口：回执必须说清选了谁、还有谁」：single window has no ambiguity note |
| 9 | `CanvasTest` | `test_bad_png_raises` | 覆盖「A class whose instances are single test cases」：bad png raises |
| 10 | `CanvasTest` | `test_blank_and_tiny_images` | 覆盖「A class whose instances are single test cases」：blank and tiny images |
| 11 | `CanvasTest` | `test_cursor_center_pixel_stays_visible` | 覆盖「A class whose instances are single test cases」：cursor center pixel stays visible |
| 12 | `CanvasTest` | `test_cursor_crosshair_is_wide_and_labelled` | 覆盖「A class whose instances are single test cases」：cursor crosshair is wide and labelled |
| 13 | `CanvasTest` | `test_cursor_font_screen_size_is_scale_consistent` | 覆盖「A class whose instances are single test cases」：cursor font screen size is scale consistent |
| 14 | `CanvasTest` | `test_cursor_mark_follows_screen_extent` | 覆盖「A class whose instances are single test cases」：cursor mark follows screen extent |
| 15 | `CanvasTest` | `test_grid_and_cursor_change_pixels` | 覆盖「A class whose instances are single test cases」：grid and cursor change pixels |
| 16 | `CanvasTest` | `test_offset_maps_screen_units_to_sent_pixels` | 覆盖「A class whose instances are single test cases」：offset maps screen units to sent pixels |
| 17 | `CanvasTest` | `test_scales_and_reports` | 覆盖「A class whose instances are single test cases」：scales and reports |
| 18 | `CanvasTest` | `test_tiny_area_hides_cursor_label` | 覆盖「A class whose instances are single test cases」：tiny area hides cursor label |
| 19 | `CaptureStoreTest` | `test_image_coordinates_map_with_origin_and_scale` | 覆盖「A class whose instances are single test cases」：image coordinates map with origin and scale |
| 20 | `CaptureStoreTest` | `test_out_of_image_and_wrong_session_are_rejected` | 覆盖「A class whose instances are single test cases」：out of image and wrong session are rejected |
| 21 | `CaptureStoreTest` | `test_ttl_and_capacity_evict_old_entries` | 覆盖「A class whose instances are single test cases」：ttl and capacity evict old entries |
| 22 | `ClickEvidenceTest` | `test_changed_is_not_measured_for_move` | 覆盖「点击回执要能自证：打中了什么、界面动没动」：changed is not measured for move |
| 23 | `ClickEvidenceTest` | `test_changed_is_zero_when_nothing_moves` | 覆盖「点击回执要能自证：打中了什么、界面动没动」：changed is zero when nothing moves |
| 24 | `ClickEvidenceTest` | `test_hit_is_omitted_without_a_hit_port` | 覆盖「点击回执要能自证：打中了什么、界面动没动」：hit is omitted without a hit port |
| 25 | `ClickEvidenceTest` | `test_hit_report_is_included` | 覆盖「点击回执要能自证：打中了什么、界面动没动」：hit report is included |
| 26 | `ClickEvidenceTest` | `test_local_still_is_resampled_once` | 覆盖「点击回执要能自证：打中了什么、界面动没动」：local still is resampled once |
| 27 | `ClickEvidenceTest` | `test_navigation_is_reported_when_local_pixels_do_not_move` | 点卡片跳详情页：落点 200×200 没变，但顶层窗口换了，不能读成没点中。 |
| 28 | `ClickEvidenceTest` | `test_shot_follows_the_landed_window_not_the_title` | 点击落在播放器窗口时，回图必须拍播放器，而不是标题命中的详情页。 |
| 29 | `ConfigTest` | `test_bad_bool_raises` | 开关只认 0 或 1：其他写法直接报错，不静默取默认。 |
| 30 | `ConfigTest` | `test_bad_values_fall_back` | 覆盖「A class whose instances are single test cases」：bad values fall back |
| 31 | `ConfigTest` | `test_missing_file_uses_defaults` | 覆盖「A class whose instances are single test cases」：missing file uses defaults |
| 32 | `ConfigTest` | `test_values_are_read_and_clamped` | 覆盖「A class whose instances are single test cases」：values are read and clamped |
| 33 | `CoordsTest` | `test_geometry_reports_ratio` | 覆盖「A class whose instances are single test cases」：geometry reports ratio |
| 34 | `CoordsTest` | `test_rect_bounds_and_intersection` | 覆盖「A class whose instances are single test cases」：rect bounds and intersection |
| 35 | `CoordsTest` | `test_rect_rejects_empty` | 覆盖「A class whose instances are single test cases」：rect rejects empty |
| 36 | `DiffTest` | `test_different_image_changes` | 覆盖「A class whose instances are single test cases」：different image changes |
| 37 | `DiffTest` | `test_probe_region_follows_the_point_and_clips` | 覆盖「A class whose instances are single test cases」：probe region follows the point and clips |
| 38 | `DiffTest` | `test_same_image_has_no_change` | 覆盖「A class whose instances are single test cases」：same image has no change |
| 39 | `EyeToolTest` | `test_annotate_both_returns_annotated_then_raw` | 覆盖「A class whose instances are single test cases」：annotate both returns annotated then raw |
| 40 | `EyeToolTest` | `test_annotate_raw_skips_grid_and_overlay` | 覆盖「A class whose instances are single test cases」：annotate raw skips grid and overlay |
| 41 | `EyeToolTest` | `test_annotate_unknown_value_is_rejected` | 覆盖「A class whose instances are single test cases」：annotate unknown value is rejected |
| 42 | `EyeToolTest` | `test_capture_id_and_image_mapping_are_returned` | 覆盖「A class whose instances are single test cases」：capture id and image mapping are returned |
| 43 | `EyeToolTest` | `test_description_names_the_guide_lines` | 覆盖「A class whose instances are single test cases」：description names the guide lines |
| 44 | `EyeToolTest` | `test_grid_switch_is_reported` | 覆盖「A class whose instances are single test cases」：grid switch is reported |
| 45 | `EyeToolTest` | `test_note_reports_mixed_scale` | 覆盖「A class whose instances are single test cases」：note reports mixed scale |
| 46 | `EyeToolTest` | `test_notes_report_shrinking_and_blank` | 覆盖「A class whose instances are single test cases」：notes report shrinking and blank |
| 47 | `EyeToolTest` | `test_oversized_region_rejected` | 覆盖「A class whose instances are single test cases」：oversized region rejected |
| 48 | `EyeToolTest` | `test_region_is_clipped_to_screen` | 覆盖「A class whose instances are single test cases」：region is clipped to screen |
| 49 | `EyeToolTest` | `test_region_needs_four_numbers` | 覆盖「A class whose instances are single test cases」：region needs four numbers |
| 50 | `EyeToolTest` | `test_returns_image_attachment` | 覆盖「A class whose instances are single test cases」：returns image attachment |
| 51 | `EyeToolTest` | `test_unknown_argument_rejected` | 覆盖「A class whose instances are single test cases」：unknown argument rejected |
| 52 | `HoverCaptureTest` | `test_grid_step_can_be_tightened_for_small_targets` | 覆盖「悬停取图：移光标与截图必须在同一次调用内完成」：grid step can be tightened for small targets |
| 53 | `HoverCaptureTest` | `test_hover_is_blocked_in_plan_mode` | 覆盖「悬停取图：移光标与截图必须在同一次调用内完成」：hover is blocked in plan mode |
| 54 | `HoverCaptureTest` | `test_hover_moves_cursor_before_capture` | 覆盖「悬停取图：移光标与截图必须在同一次调用内完成」：hover moves cursor before capture |
| 55 | `HoverCaptureTest` | `test_hover_outside_the_screen_is_rejected` | 覆盖「悬停取图：移光标与截图必须在同一次调用内完成」：hover outside the screen is rejected |
| 56 | `HoverCaptureTest` | `test_hover_path_is_walked_before_the_endpoint` | 覆盖「悬停取图：移光标与截图必须在同一次调用内完成」：hover path is walked before the endpoint |
| 57 | `HoverCaptureTest` | `test_hover_path_length_is_limited` | 覆盖「悬停取图：移光标与截图必须在同一次调用内完成」：hover path length is limited |
| 58 | `HoverCaptureTest` | `test_hover_path_requires_hover` | 覆盖「悬停取图：移光标与截图必须在同一次调用内完成」：hover path requires hover |
| 59 | `HoverCaptureTest` | `test_hover_requires_two_integers` | 覆盖「悬停取图：移光标与截图必须在同一次调用内完成」：hover requires two integers |
| 60 | `HoverCaptureTest` | `test_hover_settle_is_reported_and_clamped` | 覆盖「悬停取图：移光标与截图必须在同一次调用内完成」：hover settle is reported and clamped |
| 61 | `HoverCaptureTest` | `test_hover_wiggle_moves_around_and_returns` | 覆盖「悬停取图：移光标与截图必须在同一次调用内完成」：hover wiggle moves around and returns |
| 62 | `HoverCaptureTest` | `test_hover_wiggle_recovers_if_target_warps_cursor` | 覆盖「悬停取图：移光标与截图必须在同一次调用内完成」：hover wiggle recovers if target warps cursor |
| 63 | `IsolationTest` | `test_input_guard_is_reentrant_in_one_thread` | 覆盖「A class whose instances are single test cases」：input guard is reentrant in one thread |
| 64 | `IsolationTest` | `test_input_lock_times_out_for_another_thread` | 覆盖「A class whose instances are single test cases」：input lock times out for another thread |
| 65 | `IsolationTest` | `test_unavailable_backend_reports` | 覆盖「A class whose instances are single test cases」：unavailable backend reports |
| 66 | `KeyboardToolTest` | `test_bad_parameters` | 覆盖「A class whose instances are single test cases」：bad parameters |
| 67 | `KeyboardToolTest` | `test_plan_gate_blocks` | 覆盖「A class whose instances are single test cases」：plan gate blocks |
| 68 | `KeyboardToolTest` | `test_type_key_and_hotkey` | 覆盖「A class whose instances are single test cases」：type key and hotkey |
| 69 | `KeysTest` | `test_aliases_normalize` | 覆盖「A class whose instances are single test cases」：aliases normalize |
| 70 | `KeysTest` | `test_canonical_set_is_coverable` | 覆盖「A class whose instances are single test cases」：canonical set is coverable |
| 71 | `KeysTest` | `test_hotkey_forms` | 覆盖「A class whose instances are single test cases」：hotkey forms |
| 72 | `KeysTest` | `test_hotkey_rejects_bad_shapes` | 覆盖「A class whose instances are single test cases」：hotkey rejects bad shapes |
| 73 | `KeysTest` | `test_unknown_key_names_hint` | 覆盖「A class whose instances are single test cases」：unknown key names hint |
| 74 | `LocatorToolsTest` | `test_click_region_clicks_the_rectangle_center` | 覆盖「A class whose instances are single test cases」：click region clicks the rectangle center |
| 75 | `LocatorToolsTest` | `test_click_region_maps_image_rect_to_screen` | 覆盖「A class whose instances are single test cases」：click region maps image rect to screen |
| 76 | `LocatorToolsTest` | `test_click_text_uses_clickable_point` | 覆盖「A class whose instances are single test cases」：click text uses clickable point |
| 77 | `LocatorToolsTest` | `test_find_empty_result_tells_model_not_to_repeat` | 覆盖「A class whose instances are single test cases」：find empty result tells model not to repeat |
| 78 | `LocatorToolsTest` | `test_find_returns_uia_matches` | 覆盖「A class whose instances are single test cases」：find returns uia matches |
| 79 | `LocatorToolsTest` | `test_find_without_locator_reports_unavailable` | 覆盖「A class whose instances are single test cases」：find without locator reports unavailable |
| 80 | `LocatorToolsTest` | `test_keyboard_type_reports_focused_control` | 覆盖「A class whose instances are single test cases」：keyboard type reports focused control |
| 81 | `LocatorToolsTest` | `test_type_into_accepts_a_visual_rect_without_uia` | 覆盖「A class whose instances are single test cases」：type into accepts a visual rect without uia |
| 82 | `LocatorToolsTest` | `test_type_into_clears_types_and_submits` | 覆盖「A class whose instances are single test cases」：type into clears types and submits |
| 83 | `LocatorToolsTest` | `test_uia_locator_parses_powershell_json` | 覆盖「A class whose instances are single test cases」：uia locator parses powershell json |
| 84 | `MacOSTableTest` | `test_keycodes_cover_canonical_names` | 覆盖「不启动系统库，只校验键码表与结构体拼装」：keycodes cover canonical names |
| 85 | `MacOSTableTest` | `test_point_and_unknown_key` | 覆盖「不启动系统库，只校验键码表与结构体拼装」：point and unknown key |
| 86 | `MacOSTableTest` | `test_scroll_delta_matches_contract` | 覆盖「不启动系统库，只校验键码表与结构体拼装」：scroll delta matches contract |
| 87 | `MouseToolTest` | `test_drag_scroll_and_cursor` | 覆盖「A class whose instances are single test cases」：drag scroll and cursor |
| 88 | `MouseToolTest` | `test_image_coordinates_are_converted_by_the_tool` | 覆盖「A class whose instances are single test cases」：image coordinates are converted by the tool |
| 89 | `MouseToolTest` | `test_image_coordinates_need_a_valid_capture` | 覆盖「A class whose instances are single test cases」：image coordinates need a valid capture |
| 90 | `MouseToolTest` | `test_move_and_click` | 覆盖「A class whose instances are single test cases」：move and click |
| 91 | `MouseToolTest` | `test_out_of_screen_point_rejected` | 覆盖「A class whose instances are single test cases」：out of screen point rejected |
| 92 | `MouseToolTest` | `test_parameter_matrix` | 覆盖「A class whose instances are single test cases」：parameter matrix |
| 93 | `MouseToolTest` | `test_plan_gate` | 覆盖「A class whose instances are single test cases」：plan gate |
| 94 | `PipelineTest` | `test_destructive_and_read_only_checks` | 覆盖「A class whose instances are single test cases」：destructive and read only checks |
| 95 | `PipelineTest` | `test_run_enforces_total_timeout_after_a_step` | 覆盖「A class whose instances are single test cases」：run enforces total timeout after a step |
| 96 | `PipelineTest` | `test_run_honours_expect_failure` | 覆盖「A class whose instances are single test cases」：run honours expect failure |
| 97 | `PipelineTest` | `test_run_stops_on_failure_and_logs_steps` | 覆盖「A class whose instances are single test cases」：run stops on failure and logs steps |
| 98 | `PipelineTest` | `test_scalar_app_and_step_limits` | 覆盖「A class whose instances are single test cases」：scalar app and step limits |
| 99 | `PipelineTest` | `test_window_string_and_wait_ms_are_accepted` | 覆盖「A class whose instances are single test cases」：window string and wait ms are accepted |
| 100 | `PluginTest` | `test_every_declared_factory_has_a_node_and_vice_versa` | 片段里的工具节点与模块里的 `make_tool_*` 一一对应，不多不少。 |
| 101 | `PluginTest` | `test_fragment_declares_thirteen_tool_factories` | 工具集是声明式的：片段列出 12 个工具节点 + 1 个 runtime，不再由开关装配。 |
| 102 | `ScaleHintTest` | `test_shrunk_image_reports_the_multiplier` | 覆盖「缩图必须给出换算示例，避免每次心算比例」：shrunk image reports the multiplier |
| 103 | `ShotTest` | `test_keyboard_shot_returns_image` | 覆盖「动作自带回图：点完/打完就在同一次调用里返回图片」：keyboard shot returns image |
| 104 | `ShotTest` | `test_mouse_shot_returns_image_and_receipt` | 覆盖「动作自带回图：点完/打完就在同一次调用里返回图片」：mouse shot returns image and receipt |
| 105 | `ShotTest` | `test_mouse_without_shot_returns_plain_dict` | 覆盖「动作自带回图：点完/打完就在同一次调用里返回图片」：mouse without shot returns plain dict |
| 106 | `ShotTest` | `test_shot_region_is_clipped` | 覆盖「动作自带回图：点完/打完就在同一次调用里返回图片」：shot region is clipped |
| 107 | `ShotTest` | `test_shot_region_shape_is_validated` | 覆盖「动作自带回图：点完/打完就在同一次调用里返回图片」：shot region shape is validated |
| 108 | `ShotTest` | `test_shot_rejected_for_cursor_query` | 覆盖「动作自带回图：点完/打完就在同一次调用里返回图片」：shot rejected for cursor query |
| 109 | `SlotFactoryTest` | `test_factories_construct_one_tool_each` | 每个工厂只造一个实例，不是对批量结果的切片。 |
| 110 | `SlotFactoryTest` | `test_factories_share_one_capture_store` | 拿 captures 的工具必须拿到同一份：截图与鼠标靠它对齐。 |
| 111 | `SlotFactoryTest` | `test_one_runtime_feeds_every_factory` | 装配只建一份 runtime：12 个工厂拿到的 captures 是同一对象。 |
| 112 | `WaitToolTest` | `test_bad_parameters` | 覆盖「A class whose instances are single test cases」：bad parameters |
| 113 | `WaitToolTest` | `test_change_on_a_minimized_window_is_rejected` | 覆盖「A class whose instances are single test cases」：change on a minimized window is rejected |
| 114 | `WaitToolTest` | `test_change_satisfies_immediately` | 覆盖「A class whose instances are single test cases」：change satisfies immediately |
| 115 | `WaitToolTest` | `test_change_times_out_without_raising` | 覆盖「A class whose instances are single test cases」：change times out without raising |
| 116 | `WaitToolTest` | `test_title_change_satisfies_change_without_pixel_motion` | 覆盖「A class whose instances are single test cases」：title change satisfies change without pixel motion |
| 117 | `WaitToolTest` | `test_unknown_argument_rejected` | 覆盖「A class whose instances are single test cases」：unknown argument rejected |
| 118 | `WaitToolTest` | `test_window_appears` | 覆盖「A class whose instances are single test cases」：window appears |
| 119 | `WaitToolTest` | `test_window_condition_needs_a_title` | 覆盖「A class whose instances are single test cases」：window condition needs a title |
| 120 | `WaitToolTest` | `test_window_disappeared_before_waiting_is_flagged_as_already` | 覆盖「A class whose instances are single test cases」：window disappeared before waiting is flagged as already |
| 121 | `WaitToolTest` | `test_window_disappears_times_out` | 覆盖「A class whose instances are single test cases」：window disappears times out |
| 122 | `WaitToolTest` | `test_window_that_already_exists_is_flagged_as_already` | 覆盖「A class whose instances are single test cases」：window that already exists is flagged as already |
| 123 | `Win32TableTest` | `test_activate_uses_foreground_path` | 覆盖「A class whose instances are single test cases」：activate uses foreground path |
| 124 | `Win32TableTest` | `test_crop_bgra_uses_top_down_rows` | 覆盖「A class whose instances are single test cases」：crop bgra uses top down rows |
| 125 | `Win32TableTest` | `test_find_prefers_foreground_then_z_order` | 同名窗口：前台优先，其次 Z 序，最后才是面积。 |
| 126 | `Win32TableTest` | `test_find_without_foreground_falls_back_to_z_order` | 覆盖「A class whose instances are single test cases」：find without foreground falls back to z order |
| 127 | `Win32TableTest` | `test_hit_probe_reports_class_and_root_title` | 覆盖「A class whose instances are single test cases」：hit probe reports class and root title |
| 128 | `Win32TableTest` | `test_hit_probe_returns_empty_when_nothing_is_there` | 覆盖「A class whose instances are single test cases」：hit probe returns empty when nothing is there |
| 129 | `Win32TableTest` | `test_key_table_covers_canonical_names` | 覆盖「A class whose instances are single test cases」：key table covers canonical names |
| 130 | `Win32TableTest` | `test_minimized_capture_restores_without_stealing_focus` | 覆盖「A class whose instances are single test cases」：minimized capture restores without stealing focus |
| 131 | `Win32TableTest` | `test_scroll_delta_matches_contract` | 覆盖「A class whose instances are single test cases」：scroll delta matches contract |
| 132 | `Win32TableTest` | `test_uniform_detection_catches_black_frames` | 覆盖「A class whose instances are single test cases」：uniform detection catches black frames |
| 133 | `Win32TableTest` | `test_utf16_units_and_unknown_key` | 覆盖「A class whose instances are single test cases」：utf16 units and unknown key |
| 134 | `Win32TableTest` | `test_visible_window_activates_only_when_asked` | 覆盖「A class whose instances are single test cases」：visible window activates only when asked |
| 135 | `Win32TableTest` | `test_visible_window_is_left_alone` | 覆盖「A class whose instances are single test cases」：visible window is left alone |
| 136 | `Win32TableTest` | `test_window_capture_does_not_touch_screen_grab` | 覆盖「A class whose instances are single test cases」：window capture does not touch screen grab |
| 137 | `WindowActivationTest` | `test_activation_reports_matched_when_titles_collide` | 覆盖「手部动作可以带 window / hwnd：先置前，再落点」：activation reports matched when titles collide |
| 138 | `WindowActivationTest` | `test_cursor_query_does_not_activate` | 覆盖「手部动作可以带 window / hwnd：先置前，再落点」：cursor query does not activate |
| 139 | `WindowActivationTest` | `test_failed_activation_blocks_input` | 覆盖「手部动作可以带 window / hwnd：先置前，再落点」：failed activation blocks input |
| 140 | `WindowActivationTest` | `test_keyboard_activates_before_typing` | 覆盖「手部动作可以带 window / hwnd：先置前，再落点」：keyboard activates before typing |
| 141 | `WindowActivationTest` | `test_mouse_activates_before_click` | 覆盖「手部动作可以带 window / hwnd：先置前，再落点」：mouse activates before click |
| 142 | `WindowAppOpenTest` | `test_app_launches_and_returns_hwnd` | 覆盖「A class whose instances are single test cases」：app launches and returns hwnd |
| 143 | `WindowAppOpenTest` | `test_app_name_resolves_start_menu_shortcut` | 覆盖「A class whose instances are single test cases」：app name resolves start menu shortcut |
| 144 | `WindowAppOpenTest` | `test_open_binds_a_new_window_instead_of_stale_title_match` | 覆盖「A class whose instances are single test cases」：open binds a new window instead of stale title match |
| 145 | `WindowAppOpenTest` | `test_open_url_uses_default_handler` | 覆盖「A class whose instances are single test cases」：open url uses default handler |
| 146 | `WindowAppOpenTest` | `test_title_matching_ignores_invisible_format_chars` | 覆盖「A class whose instances are single test cases」：title matching ignores invisible format chars |
| 147 | `WindowAppOpenTest` | `test_window_list_and_activate` | 覆盖「A class whose instances are single test cases」：window list and activate |
| 148 | `WindowAppOpenTest` | `test_window_waits_until_visible` | 覆盖「A class whose instances are single test cases」：window waits until visible |
| 149 | `WindowCaptureTest` | `test_activate_failure_is_reported` | 覆盖「按窗口取图：走 windows 端口，而不是屏幕端口」：activate failure is reported |
| 150 | `WindowCaptureTest` | `test_activate_rejected_for_plain_screen` | 覆盖「按窗口取图：走 windows 端口，而不是屏幕端口」：activate rejected for plain screen |
| 151 | `WindowCaptureTest` | `test_activate_requested_reports_success` | 覆盖「按窗口取图：走 windows 端口，而不是屏幕端口」：activate requested reports success |
| 152 | `WindowCaptureTest` | `test_hwnd_skips_title_lookup` | 覆盖「按窗口取图：走 windows 端口，而不是屏幕端口」：hwnd skips title lookup |
| 153 | `WindowCaptureTest` | `test_missing_window_port_reports_clearly` | 覆盖「按窗口取图：走 windows 端口，而不是屏幕端口」：missing window port reports clearly |
| 154 | `WindowCaptureTest` | `test_no_matching_window` | 覆盖「按窗口取图：走 windows 端口，而不是屏幕端口」：no matching window |
| 155 | `WindowCaptureTest` | `test_region_is_passed_through` | 覆盖「按窗口取图：走 windows 端口，而不是屏幕端口」：region is passed through |
| 156 | `WindowCaptureTest` | `test_restore_only_does_not_steal_foreground` | 覆盖「按窗口取图：走 windows 端口，而不是屏幕端口」：restore only does not steal foreground |
| 157 | `WindowCaptureTest` | `test_screen_fallback_is_reported` | 覆盖「按窗口取图：走 windows 端口，而不是屏幕端口」：screen fallback is reported |
| 158 | `WindowCaptureTest` | `test_window_and_hwnd_are_exclusive` | 覆盖「按窗口取图：走 windows 端口，而不是屏幕端口」：window and hwnd are exclusive |
| 159 | `WindowCaptureTest` | `test_window_content_has_no_fallback_note` | 覆盖「按窗口取图：走 windows 端口，而不是屏幕端口」：window content has no fallback note |
| 160 | `WindowCaptureTest` | `test_window_title_routes_to_window_port` | 覆盖「按窗口取图：走 windows 端口，而不是屏幕端口」：window title routes to window port |
| 161 | `WindowHoverTest` | `test_cursor_layer_different_from_capture_window_is_reported` | 播放器画面是独立顶层窗口：取图窗口与光标那层不同时必须点明。 |
| 162 | `WindowHoverTest` | `test_hover_runs_after_activation_and_before_capture` | 覆盖「窗口悬停：先恢复/置前，再移光标，最后取图」：hover runs after activation and before capture |
| 163 | `WindowHoverTest` | `test_hover_without_window_captures_the_cursor_layer` | 没给窗口时按光标落点取那一层，避免整屏缩放后看不清控件文字。 |
| 164 | `WindowHoverTest` | `test_plain_window_capture_does_not_pass_a_prepare_hook` | 覆盖「窗口悬停：先恢复/置前，再移光标，最后取图」：plain window capture does not pass a prepare hook |

## test_visual_operator_2.py

共 47 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `InjectedInputTagTest` | `test_injected_inputs_carry_foreign_tag` | 覆盖「A class whose instances are single test cases」：injected inputs carry foreign tag |
| 2 | `InjectedInputTagTest` | `test_registered_tag_filters_keyboard_even_with_injected_bit` | 覆盖「A class whose instances are single test cases」：registered tag filters keyboard even with injected bit |
| 3 | `SlotFactoryTest` | `test_all_tools_share_one_vision_runtime` | 视觉运行时带锁与线程，必须全局唯一。 |
| 4 | `SlotFactoryTest` | `test_declared_tools_match_module_factories` | 片段里的 20 个 tool 节点 ↔ 模块 `make_tool_*` 后缀集合相等。 |
| 5 | `SlotFactoryTest` | `test_desktop_tools_share_one_capture_store` | 截图与鼠标靠同一张映射对齐，桌面工具不能各建一份。 |
| 6 | `SlotFactoryTest` | `test_factories_construct_every_tool_once` | 20 个工厂各造一个工具，名字集合与片段声明一致。 |
| 7 | `VisionRuntimeTest` | `test_actions_use_fake_backend_and_wake_on_change` | 覆盖「A class whose instances are single test cases」：actions use fake backend and wake on change |
| 8 | `VisionRuntimeTest` | `test_built_tools_keep_tool_plugin_type` | 覆盖「A class whose instances are single test cases」：built tools keep tool plugin type |
| 9 | `VisionRuntimeTest` | `test_calibration_can_be_disabled` | 覆盖「A class whose instances are single test cases」：calibration can be disabled |
| 10 | `VisionRuntimeTest` | `test_calibration_report_rejects_wrong_point_count` | 覆盖「A class whose instances are single test cases」：calibration report rejects wrong point count |
| 11 | `VisionRuntimeTest` | `test_check_error_comes_after_eye_state` | 覆盖「A class whose instances are single test cases」：check error comes after eye state |
| 12 | `VisionRuntimeTest` | `test_click_sequence_uses_same_point_conversion` | 覆盖「A class whose instances are single test cases」：click sequence uses same point conversion |
| 13 | `VisionRuntimeTest` | `test_click_tools_and_sequence_contract` | 覆盖「A class whose instances are single test cases」：click tools and sequence contract |
| 14 | `VisionRuntimeTest` | `test_confirm_after_runtime_restart_uses_durable_request_identity` | 覆盖「A class whose instances are single test cases」：confirm after runtime restart uses durable request identity |
| 15 | `VisionRuntimeTest` | `test_confirm_route_resumes_pending_call` | 覆盖「A class whose instances are single test cases」：confirm route resumes pending call |
| 16 | `VisionRuntimeTest` | `test_consent_owner_and_observation` | 覆盖「A class whose instances are single test cases」：consent owner and observation |
| 17 | `VisionRuntimeTest` | `test_context_hook_appends_full_frame` | 覆盖「A class whose instances are single test cases」：context hook appends full frame |
| 18 | `VisionRuntimeTest` | `test_context_hook_publishes_exact_model_frame` | 覆盖「A class whose instances are single test cases」：context hook publishes exact model frame |
| 19 | `VisionRuntimeTest` | `test_coordinate_tools_require_check_points` | 覆盖「A class whose instances are single test cases」：coordinate tools require check points |
| 20 | `VisionRuntimeTest` | `test_desktop_tool_requires_authorization_and_blocks_core_overlap` | 覆盖「A class whose instances are single test cases」：desktop tool requires authorization and blocks core overlap |
| 21 | `VisionRuntimeTest` | `test_desktop_tools_are_registered_and_authorized` | 覆盖「A class whose instances are single test cases」：desktop tools are registered and authorized |
| 22 | `VisionRuntimeTest` | `test_five_calibration_failures_close_eyes` | 覆盖「A class whose instances are single test cases」：five calibration failures close eyes |
| 23 | `VisionRuntimeTest` | `test_focus_accepts_10px_region` | 覆盖「A class whose instances are single test cases」：focus accepts 10px region |
| 24 | `VisionRuntimeTest` | `test_focus_region_and_move_focus` | 覆盖「A class whose instances are single test cases」：focus region and move focus |
| 25 | `VisionRuntimeTest` | `test_focus_region_maps_compressed_image_center` | 覆盖「A class whose instances are single test cases」：focus region maps compressed image center |
| 26 | `VisionRuntimeTest` | `test_human_mouse_takeover_after_100px` | 覆盖「A class whose instances are single test cases」：human mouse takeover after 100px |
| 27 | `VisionRuntimeTest` | `test_input_monitor_fires_once_in_worker` | 覆盖「A class whose instances are single test cases」：input monitor fires once in worker |
| 28 | `VisionRuntimeTest` | `test_key_fallback_reports_alt_tab_success_and_win_failure` | 覆盖「A class whose instances are single test cases」：key fallback reports alt tab success and win failure |
| 29 | `VisionRuntimeTest` | `test_key_shortcut_uses_sendinput_batch` | 覆盖「A class whose instances are single test cases」：key shortcut uses sendinput batch |
| 30 | `VisionRuntimeTest` | `test_model_point_matches_user_example` | 覆盖「A class whose instances are single test cases」：model point matches user example |
| 31 | `VisionRuntimeTest` | `test_model_point_uses_both_image_sizes` | 覆盖「A class whose instances are single test cases」：model point uses both image sizes |
| 32 | `VisionRuntimeTest` | `test_model_stretched_image_uses_independent_axes` | 覆盖「A class whose instances are single test cases」：model stretched image uses independent axes |
| 33 | `VisionRuntimeTest` | `test_move_focus_tool_executes_without_check_points` | 覆盖「A class whose instances are single test cases」：move focus tool executes without check points |
| 34 | `VisionRuntimeTest` | `test_native_full_image_is_screen_identity` | 覆盖「A class whose instances are single test cases」：native full image is screen identity |
| 35 | `VisionRuntimeTest` | `test_new_consent_call_supersedes_pending_request` | 覆盖「A class whose instances are single test cases」：new consent call supersedes pending request |
| 36 | `VisionRuntimeTest` | `test_observation_includes_multiple_frames` | 覆盖「A class whose instances are single test cases」：observation includes multiple frames |
| 37 | `VisionRuntimeTest` | `test_on_demand_capture_replaces_background_sampling` | 覆盖「A class whose instances are single test cases」：on demand capture replaces background sampling |
| 38 | `VisionRuntimeTest` | `test_random_calibration_points` | 覆盖「A class whose instances are single test cases」：random calibration points |
| 39 | `VisionRuntimeTest` | `test_reject_does_not_open` | 覆盖「A class whose instances are single test cases」：reject does not open |
| 40 | `VisionRuntimeTest` | `test_single_click_count_and_interval` | 覆盖「A class whose instances are single test cases」：single click count and interval |
| 41 | `VisionRuntimeTest` | `test_step_log_path_uses_error_log_root` | 覆盖「A class whose instances are single test cases」：step log path uses error log root |
| 42 | `VisionRuntimeTest` | `test_step_log_writes_jsonl_and_reports_failure` | 覆盖「A class whose instances are single test cases」：step log writes jsonl and reports failure |
| 43 | `VisionRuntimeTest` | `test_tools_require_consent_and_close_cleanly` | 覆盖「A class whose instances are single test cases」：tools require consent and close cleanly |
| 44 | `VisionRuntimeTest` | `test_trajectory_duration_and_same_point_skip` | 覆盖「A class whose instances are single test cases」：trajectory duration and same point skip |
| 45 | `VisionRuntimeTest` | `test_user_takeover_closes_eyes_and_blocks_actions` | 覆盖「A class whose instances are single test cases」：user takeover closes eyes and blocks actions |
| 46 | `VisionRuntimeTest` | `test_visual_skill_is_registered` | 覆盖「A class whose instances are single test cases」：visual skill is registered |
| 47 | `VisionRuntimeTest` | `test_zero_move_is_not_reported_as_moved` | 覆盖「A class whose instances are single test cases」：zero move is not reported as moved |

## test_visualization.py

共 8 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `VisualizationFactsTest` | `test_real_plugin_unloads_and_reenables_without_host_replacement` | 覆盖「A class whose instances are single test cases」：real plugin unloads and reenables without host replacement |
| 2 | `VisualizationFactsTest` | `test_revision_idempotence_conflicts_removal_and_session_isolation` | 覆盖「A class whose instances are single test cases」：revision idempotence conflicts removal and session isolation |
| 3 | `VisualizationFactsTest` | `test_task_retry_uses_recorded_fact_after_source_disappears` | 覆盖「A class whose instances are single test cases」：task retry uses recorded fact after source disappears |
| 4 | `VisualizationFactsTest` | `test_tool_requires_fact_recording_context` | 覆盖「A class whose instances are single test cases」：tool requires fact recording context |
| 5 | `VisualizationValidationTest` | `test_all_components_accept_valid_data_and_return_independent_snapshots` | 覆盖「A class whose instances are single test cases」：all components accept valid data and return independent snapshots |
| 6 | `VisualizationValidationTest` | `test_invalid_numbers_fields_versions_and_payload_limits_fail` | 覆盖「A class whose instances are single test cases」：invalid numbers fields versions and payload limits fail |
| 7 | `VisualizationValidationTest` | `test_proportions_empty_state_zero_total_and_progress_bounds` | 覆盖「A class whose instances are single test cases」：proportions empty state zero total and progress bounds |
| 8 | `VisualizationValidationTest` | `test_references_dimensions_and_nested_cells_fail` | 覆盖「A class whose instances are single test cases」：references dimensions and nested cells fail |

## test_visualization_browser.py

共 7 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `VisualizationBrowserTest` | `test_invalid_view_state_requires_visible_reset` | 覆盖「A class whose instances are single test cases」：invalid view state requires visible reset |
| 2 | `VisualizationBrowserTest` | `test_plugin_unload_reenable_and_two_session_state_isolation` | 覆盖「A class whose instances are single test cases」：plugin unload reenable and two session state isolation |
| 3 | `VisualizationBrowserTest` | `test_progress_defaults_to_presentation_and_editing_has_inset_selection` | 覆盖「A class whose instances are single test cases」：progress defaults to presentation and editing has inset selection |
| 4 | `VisualizationBrowserTest` | `test_proportion_selection_filter_refresh_themes_and_narrow_view` | 覆盖「A class whose instances are single test cases」：proportion selection filter refresh themes and narrow view |
| 5 | `VisualizationBrowserTest` | `test_revision_order_duplicates_delete_and_unknown_version` | 覆盖「A class whose instances are single test cases」：revision order duplicates delete and unknown version |
| 6 | `VisualizationBrowserTest` | `test_table_text_is_safe_sorting_and_exports` | 覆盖「A class whose instances are single test cases」：table text is safe sorting and exports |
| 7 | `VisualizationBrowserTest` | `test_unknown_protocol_is_visible_and_does_not_break_valid_cards` | 覆盖「A class whose instances are single test cases」：unknown protocol is visible and does not break valid cards |

## test_visualization_browser_extra.py

共 4 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `VisualizationExtraBrowserTest` | `test_bar_line_donut_flow_and_time_components_have_selectable_data` | 覆盖「A class whose instances are single test cases」：bar line donut flow and time components have selectable data |
| 2 | `VisualizationExtraBrowserTest` | `test_controls_persist_and_insert_only_once` | 覆盖「A class whose instances are single test cases」：controls persist and insert only once |
| 3 | `VisualizationExtraBrowserTest` | `test_mermaid_flow_sequence_bad_graph_and_svg_export_are_isolated` | 覆盖「A class whose instances are single test cases」：mermaid flow sequence bad graph and svg export are isolated |
| 4 | `VisualizationExtraBrowserTest` | `test_real_task_states_cancel_reconnect_and_terminal_refresh` | 覆盖「A class whose instances are single test cases」：real task states cancel reconnect and terminal refresh |

## test_visualization_extra.py

共 5 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ExtraVisualizationTest` | `test_controls_reject_unknown_types_invalid_choices_and_duplicate_ids` | 覆盖「A class whose instances are single test cases」：controls reject unknown types invalid choices and duplicate ids |
| 2 | `ExtraVisualizationTest` | `test_mermaid_accepts_flow_sequence_and_blocks_active_content` | 覆盖「A class whose instances are single test cases」：mermaid accepts flow sequence and blocks active content |
| 3 | `ExtraVisualizationTest` | `test_periods_units_and_status_are_required` | 覆盖「A class whose instances are single test cases」：periods units and status are required |
| 4 | `ExtraVisualizationTest` | `test_range_values_align_with_step_and_bound_precision` | 覆盖「A class whose instances are single test cases」：range values align with step and bound precision |
| 5 | `ExtraVisualizationTest` | `test_task_references_are_bounded_and_unique` | 覆盖「A class whose instances are single test cases」：task references are bounded and unique |

## test_visualization_renderers.py

共 3 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `VisualizationRendererTest` | `test_failed_chart_dependency_is_local_and_reload_retries` | 覆盖「A class whose instances are single test cases」：failed chart dependency is local and reload retries |
| 2 | `VisualizationRendererTest` | `test_structured_flow_labels_cannot_inject_graph_or_active_content` | 覆盖「A class whose instances are single test cases」：structured flow labels cannot inject graph or active content |
| 3 | `VisualizationRendererTest` | `test_wheel_scrolls_conversation_over_charts_controls_and_diagrams` | 覆盖「A class whose instances are single test cases」：wheel scrolls conversation over charts controls and diagrams |

## test_wake_isolation.py

共 3 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `WakeIsolationTest` | `test_later_ordinary_input_restores_full_history` | 覆盖「A class whose instances are single test cases」：later ordinary input restores full history |
| 2 | `WakeIsolationTest` | `test_model_request_keeps_prompts_but_drops_summary_and_compaction_offset` | 覆盖「A class whose instances are single test cases」：model request keeps prompts but drops summary and compaction offset |
| 3 | `WakeIsolationTest` | `test_only_latest_wake_job_and_its_tool_chain_are_visible` | 覆盖「A class whose instances are single test cases」：only latest wake job and its tool chain are visible |

## test_wake_scheduler.py

共 16 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `QueueDedupeTest` | `test_dedupe_key_does_not_create_second_item` | 覆盖「A class whose instances are single test cases」：dedupe key does not create second item |
| 2 | `RealMeshDispatcherTest` | `test_busy_target_is_queued_with_dedupe_key` | 覆盖「A class whose instances are single test cases」：busy target is queued with dedupe key |
| 3 | `RealMeshDispatcherTest` | `test_idle_dispatch_goes_through_mesh_activator` | 覆盖「A class whose instances are single test cases」：idle dispatch goes through mesh activator |
| 4 | `RealMeshDispatcherTest` | `test_process_lock_allows_one_scheduler` | 覆盖「A class whose instances are single test cases」：process lock allows one scheduler |
| 5 | `RealMeshDispatcherTest` | `test_terminal_jobs_are_pruned` | 覆盖「A class whose instances are single test cases」：terminal jobs are pruned |
| 6 | `WakeSchedulerTest` | `test_cancel_prevents_delivery` | 覆盖「A class whose instances are single test cases」：cancel prevents delivery |
| 7 | `WakeSchedulerTest` | `test_invalid_schedules_are_rejected` | 覆盖「A class whose instances are single test cases」：invalid schedules are rejected |
| 8 | `WakeSchedulerTest` | `test_list_filters_by_target_and_owner` | 覆盖「A class whose instances are single test cases」：list filters by target and owner |
| 9 | `WakeSchedulerTest` | `test_parse_due_at_normalizes_z` | 覆盖「A class whose instances are single test cases」：parse due at normalizes z |
| 10 | `WakeSchedulerTest` | `test_restart_does_not_repeat_delivered_job` | 覆盖「A class whose instances are single test cases」：restart does not repeat delivered job |
| 11 | `WakeSchedulerTest` | `test_restart_recovers_pending_job` | 覆盖「A class whose instances are single test cases」：restart recovers pending job |
| 12 | `WakeSchedulerTest` | `test_sleep_registers_and_delivers_once` | 覆盖「A class whose instances are single test cases」：sleep registers and delivers once |
| 13 | `WakeSchedulerTest` | `test_target_must_exist_for_other_session` | 覆盖「A class whose instances are single test cases」：target must exist for other session |
| 14 | `WakeToolTest` | `test_app_wake_state_helpers` | 覆盖「A class whose instances are single test cases」：app wake state helpers |
| 15 | `WakeToolTest` | `test_schedule_rejects_past` | 覆盖「A class whose instances are single test cases」：schedule rejects past |
| 16 | `WakeToolTest` | `test_sleep_list_cancel` | 覆盖「A class whose instances are single test cases」：sleep list cancel |

## test_web_auth.py

共 26 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `CreateServerAuthTest` | `test_required_mode_has_no_embedded_bypass` | 覆盖「A class whose instances are single test cases」：required mode has no embedded bypass |
| 2 | `CredentialTest` | `test_store_and_verify` | 覆盖「A class whose instances are single test cases」：store and verify |
| 3 | `DesktopBootstrapTest` | `test_one_time_loopback_bootstrap_session` | 覆盖「A class whose instances are single test cases」：one time loopback bootstrap session |
| 4 | `GuiAutoProvisionTest` | `test_gui_startup_creates_initial_password` | 覆盖「A class whose instances are single test cases」：gui startup creates initial password |
| 5 | `PasswordTest` | `test_hash_roundtrip_and_wrong_password` | 覆盖「A class whose instances are single test cases」：hash roundtrip and wrong password |
| 6 | `PolicyTest` | `test_public_and_scope` | 覆盖「A class whose instances are single test cases」：public and scope |
| 7 | `ProviderExtensionTest` | `test_provider_module_can_supply_principal` | 覆盖「A class whose instances are single test cases」：provider module can supply principal |
| 8 | `RequestBoundaryTest` | `test_trusted_proxy_and_host` | 覆盖「A class whose instances are single test cases」：trusted proxy and host |
| 9 | `RuntimeTest` | `test_config_reads_auth_section` | 覆盖「A class whose instances are single test cases」：config reads auth section |
| 10 | `RuntimeTest` | `test_login_issues_session_and_csrf` | 覆盖「A class whose instances are single test cases」：login issues session and csrf |
| 11 | `RuntimeTest` | `test_public_without_password_is_blocked` | 覆盖「A class whose instances are single test cases」：public without password is blocked |
| 12 | `RuntimeTest` | `test_unusable_auth_dir_falls_back` | 覆盖「A class whose instances are single test cases」：unusable auth dir falls back |
| 13 | `SchemaDefaultTest` | `test_schema_uses_copy_not_alias` | 覆盖「A class whose instances are single test cases」：schema uses copy not alias |
| 14 | `SessionTest` | `test_create_validate_and_revoke` | 覆盖「A class whose instances are single test cases」：create validate and revoke |
| 15 | `SessionTest` | `test_expiry` | 覆盖「A class whose instances are single test cases」：expiry |
| 16 | `StreamSessionTest` | `test_stream_drops_revoked_session` | 覆盖「A class whose instances are single test cases」：stream drops revoked session |
| 17 | `TlsGuardTest` | `test_tls_wraps_socket_and_reports_failure` | 覆盖「A class whose instances are single test cases」：tls wraps socket and reports failure |
| 18 | `TokenCliTest` | `test_lock_failure_is_reported_without_traceback` | 覆盖「A class whose instances are single test cases」：lock failure is reported without traceback |
| 19 | `TokenTest` | `test_cross_process_issue_keeps_all_tokens` | 覆盖「A class whose instances are single test cases」：cross process issue keeps all tokens |
| 20 | `TokenTest` | `test_duplicate_token_name_is_rejected` | 覆盖「A class whose instances are single test cases」：duplicate token name is rejected |
| 21 | `TokenTest` | `test_issue_does_not_resurrect_revoked` | 覆盖「A class whose instances are single test cases」：issue does not resurrect revoked |
| 22 | `TokenTest` | `test_issue_verify_and_revoke` | 覆盖「A class whose instances are single test cases」：issue verify and revoke |
| 23 | `TokenTest` | `test_threaded_issue_keeps_all_tokens` | 覆盖「A class whose instances are single test cases」：threaded issue keeps all tokens |
| 24 | `WebAuthHttpTest` | `test_guard_login_csrf_and_logout` | 覆盖「A class whose instances are single test cases」：guard login csrf and logout |
| 25 | `WebAuthHttpTest` | `test_healthz_reports_fallback_target` | 覆盖「A class whose instances are single test cases」：healthz reports fallback target |
| 26 | `WebAuthHttpTest` | `test_login_page_has_window_close` | 覆盖「A class whose instances are single test cases」：login page has window close |

## test_web_frontend.py

共 6 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ChannelBackpressureTest` | `test_close_returns_none_and_stops_accepting` | 覆盖「SSE 连接队列、心跳、慢消费者、关闭语义」：close returns none and stops accepting |
| 2 | `ChannelBackpressureTest` | `test_concurrent_push_and_pop_is_safe` | 覆盖「SSE 连接队列、心跳、慢消费者、关闭语义」：concurrent push and pop is safe |
| 3 | `ChannelBackpressureTest` | `test_frames_arrive_in_order` | 覆盖「SSE 连接队列、心跳、慢消费者、关闭语义」：frames arrive in order |
| 4 | `ChannelBackpressureTest` | `test_idle_returns_heartbeat_not_none` | 覆盖「SSE 连接队列、心跳、慢消费者、关闭语义」：idle returns heartbeat not none |
| 5 | `ChannelBackpressureTest` | `test_slow_consumer_drops_oldest_keeps_latest` | 队列满时丢最旧一帧——保证流不断且最终状态可见。 |
| 6 | `ContextUsagePresentationTest` | `test_ring_has_percentage_sibling_and_excludes_remaining_segment` | 覆盖「用量环内不放数字；百分比在同组圆环后显示」：ring has percentage sibling and excludes remaining segment |

## test_web_shell.py

共 65 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ConcurrencyTest` | `test_concurrent_send_queues` | 覆盖「同会话并发发送进入待发送队列；停止请求可下发」：concurrent send queues |
| 2 | `ConcurrencyTest` | `test_confirmation_saves_answer_when_dispatch_fails_and_retry_runs_once` | 覆盖「同会话并发发送进入待发送队列；停止请求可下发」：confirmation saves answer when dispatch fails and retry runs once |
| 3 | `ConcurrencyTest` | `test_insert_fact_write_failure_keeps_input_and_does_not_call_model` | 覆盖「同会话并发发送进入待发送队列；停止请求可下发」：insert fact write failure keeps input and does not call model |
| 4 | `ConcurrencyTest` | `test_insert_reports_confirmation_write_failure_and_retains_input` | 覆盖「同会话并发发送进入待发送队列；停止请求可下发」：insert reports confirmation write failure and retains input |
| 5 | `ConcurrencyTest` | `test_insert_sources_preempt_remaining_tool_calls_and_reach_next_request` | 覆盖「同会话并发发送进入待发送队列；停止请求可下发」：insert sources preempt remaining tool calls and reach next request |
| 6 | `ConcurrencyTest` | `test_stop_blocked_model_releases_run_and_accepts_new_message` | 覆盖「同会话并发发送进入待发送队列；停止请求可下发」：stop blocked model releases run and accepts new message |
| 7 | `ConcurrencyTest` | `test_stop_cancels_a_running_turn` | 停止是真取消：经 SessionRunner 的停止检查，让内核在检查点停下。 |
| 8 | `ConcurrencyTest` | `test_stop_cancels_synchronous_resource_outside_model_stream` | 覆盖「同会话并发发送进入待发送队列；停止请求可下发」：stop cancels synchronous resource outside model stream |
| 9 | `ConcurrencyTest` | `test_stop_endpoint_shape` | 覆盖「同会话并发发送进入待发送队列；停止请求可下发」：stop endpoint shape |
| 10 | `ConcurrencyTest` | `test_stop_http_returns_while_cleanup_blocks_and_preserves_new_input` | 覆盖「同会话并发发送进入待发送队列；停止请求可下发」：stop http returns while cleanup blocks and preserves new input |
| 11 | `ConcurrencyTest` | `test_stop_idle_session_still_sets_persistent_stop` | 覆盖「同会话并发发送进入待发送队列；停止请求可下发」：stop idle session still sets persistent stop |
| 12 | `ConcurrencyTest` | `test_stop_reports_failed_background_termination_and_preserves_stop` | 覆盖「同会话并发发送进入待发送队列；停止请求可下发」：stop reports failed background termination and preserves stop |
| 13 | `ConcurrencyTest` | `test_stop_settles_idle_confirmation` | 覆盖「同会话并发发送进入待发送队列；停止请求可下发」：stop settles idle confirmation |
| 14 | `DateGroupTest` | `test_groups_by_natural_day` | 覆盖「会话日期分组」：groups by natural day |
| 15 | `DateGroupTest` | `test_older_is_grouped_by_date` | 覆盖「会话日期分组」：older is grouped by date |
| 16 | `DirBrowseDriveRootTest` | `test_drive_root_parent_is_drives_layer` | 覆盖「可见根是盘根时（默认情形），相对路径不能被钉死在盘根」：drive root parent is drives layer |
| 17 | `DirBrowseDriveRootTest` | `test_relative_path_prefers_concrete_workspace_root` | 覆盖「可见根是盘根时（默认情形），相对路径不能被钉死在盘根」：relative path prefers concrete workspace root |
| 18 | `DirBrowseQueryTest` | `test_dir_browse_single_char_path_not_truncated` | `_query()` 必须返回整串：路由若用 `[0]` 取首字符，值会被截断。 |
| 19 | `DirBrowseQueryTest` | `test_ui_state_roundtrip` | 覆盖「路径查询串按整串解析，不按首字符」：ui state roundtrip |
| 20 | `EndpointTest` | `test_catalog_keeps_project_sessions_in_recent_after_deleting_project` | 覆盖「端点清单可达性与显著错误码」：catalog keeps project sessions in recent after deleting project |
| 21 | `EndpointTest` | `test_health_endpoint` | 覆盖「端点清单可达性与显著错误码」：health endpoint |
| 22 | `EndpointTest` | `test_large_history_turn_keeps_the_tail_and_pages_to_earlier_content` | 覆盖「端点清单可达性与显著错误码」：large history turn keeps the tail and pages to earlier content |
| 23 | `EndpointTest` | `test_media_endpoint_guards_root` | 覆盖「端点清单可达性与显著错误码」：media endpoint guards root |
| 24 | `EndpointTest` | `test_media_missing_file_404` | 覆盖「端点清单可达性与显著错误码」：media missing file 404 |
| 25 | `EndpointTest` | `test_pages_and_assets_served` | 覆盖「端点清单可达性与显著错误码」：pages and assets served |
| 26 | `EndpointTest` | `test_send_rejects_bad_input` | 覆盖「端点清单可达性与显著错误码」：send rejects bad input |
| 27 | `EndpointTest` | `test_setup_route_is_removed` | 覆盖「端点清单可达性与显著错误码」：setup route is removed |
| 28 | `EndpointTest` | `test_unknown_path_404` | 覆盖「端点清单可达性与显著错误码」：unknown path 404 |
| 29 | `FileViewerContractTest` | `test_absolute_path_inside_root_is_accepted` | 工具参数常给绝对路径；落在 fs_root 内必须能直接打开。 |
| 30 | `FileViewerContractTest` | `test_absolute_path_outside_root_is_forbidden` | 覆盖「文件读取端点的路径解析与越界边界」：absolute path outside root is forbidden |
| 31 | `FileViewerContractTest` | `test_binary_is_reported_not_dumped` | 覆盖「文件读取端点的路径解析与越界边界」：binary is reported not dumped |
| 32 | `FileViewerContractTest` | `test_list_absolute_path_inside_root` | 覆盖「文件读取端点的路径解析与越界边界」：list absolute path inside root |
| 33 | `FileViewerContractTest` | `test_list_outside_root_is_forbidden` | 覆盖「文件读取端点的路径解析与越界边界」：list outside root is forbidden |
| 34 | `FileViewerContractTest` | `test_list_returns_entries_with_rel_and_type` | 覆盖「文件读取端点的路径解析与越界边界」：list returns entries with rel and type |
| 35 | `FileViewerContractTest` | `test_max_chars_zero_returns_full_file` | 文件查看器显式传 0：不截断；默认调用仍保留 400000 字符保护。 |
| 36 | `FileViewerContractTest` | `test_missing_file_inside_root_is_404_not_403` | 不存在的文件与越界必须分开报告：预览期未落盘的文件是 404，不是越权。 |
| 37 | `FileViewerContractTest` | `test_relative_path_reads_text` | 覆盖「文件读取端点的路径解析与越界边界」：relative path reads text |
| 38 | `FileViewerContractTest` | `test_traversal_cannot_escape_roots` | 穿越语义：不允许逃出可见根（不是"禁止 `..`"）。 |
| 39 | `MultiRootFileViewerTest` | `test_absolute_path_in_first_root` | 覆盖「多可见根——agent 能写多盘，查看器必须看得见它们写的文件」：absolute path in first root |
| 40 | `MultiRootFileViewerTest` | `test_absolute_path_in_second_root` | 第二个根同样可达——单根实现会把它判成越界。 |
| 41 | `MultiRootFileViewerTest` | `test_list_reports_rel_against_matched_root` | 覆盖「多可见根——agent 能写多盘，查看器必须看得见它们写的文件」：list reports rel against matched root |
| 42 | `MultiRootFileViewerTest` | `test_missing_in_a_root_is_404_not_403` | 覆盖「多可见根——agent 能写多盘，查看器必须看得见它们写的文件」：missing in a root is 404 not 403 |
| 43 | `MultiRootFileViewerTest` | `test_outside_all_roots_is_forbidden` | 覆盖「多可见根——agent 能写多盘，查看器必须看得见它们写的文件」：outside all roots is forbidden |
| 44 | `MultiRootFileViewerTest` | `test_relative_path_resolves_against_each_root` | 相对路径逐个根试：命中哪个根就用哪个。 |
| 45 | `MultiRootFileViewerTest` | `test_roots_are_resolved_and_deduplicated_by_normalize` | 覆盖「多可见根——agent 能写多盘，查看器必须看得见它们写的文件」：roots are resolved and deduplicated by normalize |
| 46 | `SseContractTest` | `test_dir_browse_drives_layer` | `path=_drives_` 返回「计算机」层。 |
| 47 | `SseContractTest` | `test_dir_browse_item_shape_and_ordering` | 条目形状 {name,type,ext,path}；目录排前。 |
| 48 | `SseContractTest` | `test_dir_browse_missing_path_falls_back` | 访问不到的路径回落（不报错）——补全不能因为一个坏路径卡死。 |
| 49 | `SseContractTest` | `test_dir_browse_relative_path_uses_workspace_base` | 相对路径应基于可见根解析，且不得落到盘根。 |
| 50 | `SseContractTest` | `test_dir_browse_root_parent_is_drives` | 盘符根的 parent 是 `_drives_`，可从盘根回到计算机层。 |
| 51 | `SseContractTest` | `test_every_frame_carries_conversation_id` | 覆盖「/ ：单流多路复用与事件信封」：every frame carries conversation id |
| 52 | `SseContractTest` | `test_health_reports_model_for_header` | `/health` 须给出 model / allowed_models / 全局默认档位（顶栏与模型菜单）。 |
| 53 | `SseContractTest` | `test_history_and_sessions_endpoints` | 覆盖「/ ：单流多路复用与事件信封」：history and sessions endpoints |
| 54 | `SseContractTest` | `test_reasoning_effort_is_per_conversation` | 会话级档位不串会话：改一个不影响另一个（另一个回全局默认）。 |
| 55 | `SseContractTest` | `test_reasoning_effort_rejects_invalid` | 非法档位拒设且保留原值；缺 cid 报错。 |
| 56 | `SseContractTest` | `test_reasoning_effort_roundtrip` | 推理档位 GET/PUT 往返。 |
| 57 | `SseContractTest` | `test_sessions_carry_date_group` | 会话名录须带 date_group（会话菜单按它插分组标题）。 |
| 58 | `SseContractTest` | `test_sessions_prefer_the_persisted_title` | 覆盖「/ ：单流多路复用与事件信封」：sessions prefer the persisted title |
| 59 | `SseContractTest` | `test_sessions_sorted_by_recent_activity` | 覆盖「/ ：单流多路复用与事件信封」：sessions sorted by recent activity |
| 60 | `SseContractTest` | `test_sessions_without_title_file_return_unknown` | 没有已生成标题时返回明确的未知标题，不回读会话日志兜底。 |
| 61 | `SseContractTest` | `test_title_falls_back_to_user_message_when_generation_fails` | 覆盖「/ ：单流多路复用与事件信封」：title falls back to user message when generation fails |
| 62 | `SseContractTest` | `test_turn_events_reach_the_stream` | 覆盖「/ ：单流多路复用与事件信封」：turn events reach the stream |
| 63 | `SseContractTest` | `test_two_sessions_do_not_cross` | 覆盖「/ ：单流多路复用与事件信封」：two sessions do not cross |
| 64 | `WriteGateOverWebTest` | `test_confirm_is_session_scoped` | 覆盖「写盘门控闭环经 Web 层 —— 三步写盘（预览 → review 解锁 → 提交落盘）」：confirm is session scoped |
| 65 | `WriteGateOverWebTest` | `test_unconfirmed_commit_rejected_then_review_unlocks` | 覆盖「写盘门控闭环经 Web 层 —— 三步写盘（预览 → review 解锁 → 提交落盘）」：unconfirmed commit rejected then review unlocks |

## test_web_ui_config.py

共 24 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `CompactionUiContractTest` | `test_card_contract_has_count_tokens_and_clean_summary` | 覆盖「压缩卡片必须走现成工具壳，并在实时、历史和来源会话三条路可见」：card contract has count tokens and clean summary |
| 2 | `CompactionUiContractTest` | `test_compaction_pane_can_show_the_full_summary` | 覆盖「压缩卡片必须走现成工具壳，并在实时、历史和来源会话三条路可见」：compaction pane can show the full summary |
| 3 | `CompactionUiContractTest` | `test_module_is_bundled_and_uses_tool_shell` | 覆盖「压缩卡片必须走现成工具壳，并在实时、历史和来源会话三条路可见」：module is bundled and uses tool shell |
| 4 | `ImageLightboxDefaultModeTest` | `test_css_does_not_pin_pixel_mode_to_a_corner` | 覆盖「预览默认以 1:1 打开并双向居中」：css does not pin pixel mode to a corner |
| 5 | `ImageLightboxDefaultModeTest` | `test_default_mode_is_pixel_not_fit` | 覆盖「预览默认以 1:1 打开并双向居中」：default mode is pixel not fit |
| 6 | `ImageLightboxDefaultModeTest` | `test_pixel_mode_centers_both_axes` | 覆盖「预览默认以 1:1 打开并双向居中」：pixel mode centers both axes |
| 7 | `ImageLightboxDefaultModeTest` | `test_pixel_padding_is_small_enough_to_still_center` | 1:1 的内边距不能大：图+内边距超过视口时，margin:auto 失效、图贴顶。 |
| 8 | `ImageLightboxDefaultModeTest` | `test_stage_scroll_is_centered_not_left_top` | 覆盖「预览默认以 1:1 打开并双向居中」：stage scroll is centered not left top |
| 9 | `ToolDetailLayoutTest` | `test_desktop_shot_reuses_the_read_image_meta_block` | 覆盖「工具详情只有两种形态，不能混着来」：desktop shot reuses the read image meta block |
| 10 | `ToolDetailLayoutTest` | `test_desktop_views_do_not_mount_raw_panels` | 覆盖「工具详情只有两种形态，不能混着来」：desktop views do not mount raw panels |
| 11 | `ToolShotPreviewClickTest` | `test_both_image_views_are_clickable` | 覆盖「工具壳详情里的图片点开同一个预览」：both image views are clickable |
| 12 | `ToolShotPreviewClickTest` | `test_click_delegates_to_the_shared_lightbox` | 覆盖「工具壳详情里的图片点开同一个预览」：click delegates to the shared lightbox |
| 13 | `ToolShotPreviewClickTest` | `test_missing_aia_degrades_without_breaking_the_card` | 预览是附加能力：拿不到 `AIA` 就不该把工具卡弄坏。 |
| 14 | `WaitTitleFormatTest` | `test_countdown_says_timeout_once_the_deadline_passes` | 覆盖「`desktop_wait` 等待中倒计时，结束后在标题末尾带上实际等待时长」：countdown says timeout once the deadline passes |
| 15 | `WaitTitleFormatTest` | `test_countdown_uses_the_timeout_as_its_duration` | 覆盖「`desktop_wait` 等待中倒计时，结束后在标题末尾带上实际等待时长」：countdown uses the timeout as its duration |
| 16 | `WaitTitleFormatTest` | `test_long_durations_are_written_in_units` | 覆盖「`desktop_wait` 等待中倒计时，结束后在标题末尾带上实际等待时长」：long durations are written in units |
| 17 | `WaitTitleFormatTest` | `test_nothing_is_reported_from_the_server_while_waiting` | 覆盖「`desktop_wait` 等待中倒计时，结束后在标题末尾带上实际等待时长」：nothing is reported from the server while waiting |
| 18 | `WaitTitleFormatTest` | `test_short_durations_keep_one_decimal_of_seconds` | 覆盖「`desktop_wait` 等待中倒计时，结束后在标题末尾带上实际等待时长」：short durations keep one decimal of seconds |
| 19 | `WaitTitleFormatTest` | `test_ticker_keeps_counting_overtime_until_the_result_arrives` | 覆盖「`desktop_wait` 等待中倒计时，结束后在标题末尾带上实际等待时长」：ticker keeps counting overtime until the result arrives |
| 20 | `WaitTitleFormatTest` | `test_wait_title_prints_the_waited_time` | 覆盖「`desktop_wait` 等待中倒计时，结束后在标题末尾带上实际等待时长」：wait title prints the waited time |
| 21 | `WebUiConfigTest` | `test_blank_value_keeps_the_default` | 覆盖「A class whose instances are single test cases」：blank value keeps the default |
| 22 | `WebUiConfigTest` | `test_classic_page_wires_the_placeholder` | 配置注入与工具卡拆分：占位符、开关属性、工具视图脚本进包。 |
| 23 | `WebUiConfigTest` | `test_missing_file_defaults_items_on_steps_off` | 覆盖「A class whose instances are single test cases」：missing file defaults items on steps off |
| 24 | `WebUiConfigTest` | `test_only_digit_one_turns_a_flag_on` | 覆盖「A class whose instances are single test cases」：only digit one turns a flag on |

## test_window_chrome_ui.py

共 2 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `WindowChromeUITest` | `test_click_non_top_stale_gesture_and_failed_move_never_snap` | 覆盖「A class whose instances are single test cases」：click non top stale gesture and failed move never snap |
| 2 | `WindowChromeUITest` | `test_release_flushes_final_move_before_maximize_and_drag_restores` | 覆盖「A class whose instances are single test cases」：release flushes final move before maximize and drag restores |

## test_window_ops.py

共 39 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `ActivateWindowTest` | `test_already_foreground_stops_early` | 已在前台就不发 Alt、不挂接：那些动作会抢焦点。 |
| 2 | `ActivateWindowTest` | `test_attaches_thread_input_when_foreground_is_other` | 覆盖「前台激活：非 Windows、无句柄、已在前台、需挂接输入队列、不需挂接」：attaches thread input when foreground is other |
| 3 | `ActivateWindowTest` | `test_no_handle_is_noop` | 覆盖「前台激活：非 Windows、无句柄、已在前台、需挂接输入队列、不需挂接」：no handle is noop |
| 4 | `ActivateWindowTest` | `test_non_windows_is_noop` | 覆盖「前台激活：非 Windows、无句柄、已在前台、需挂接输入队列、不需挂接」：non windows is noop |
| 5 | `ActivateWindowTest` | `test_sets_foreground_directly_without_foreign_thread` | 前台线程号取不到时，直接 SetForegroundWindow，不挂接。 |
| 6 | `ActivateWindowTest` | `test_win32_error_is_swallowed_with_trace` | 激活失败只留痕、不抛出：抢不到焦点不该阻断启动。 |
| 7 | `CenteredGeometryTest` | `test_centers_inside_work_area` | 覆盖「按工作区居中；取不到工作区时坐标归 0、尺寸原样」：centers inside work area |
| 8 | `CenteredGeometryTest` | `test_clamps_to_work_area` | 请求比工作区大时按工作区截断。 |
| 9 | `CenteredGeometryTest` | `test_non_windows_returns_zero_origin` | 覆盖「按工作区居中；取不到工作区时坐标归 0、尺寸原样」：non windows returns zero origin |
| 10 | `CenteredGeometryTest` | `test_offset_work_area_keeps_origin` | 多显示器工作区不从 0 起时，居中要带上左上偏移。 |
| 11 | `CenteredGeometryTest` | `test_unavailable_work_area_falls_back` | SystemParametersInfoW 返回 0（读不到工作区）时退回原点。 |
| 12 | `CenteredGeometryTest` | `test_win32_error_falls_back` | SystemParametersInfoW 抛错时退回原点，不让启动失败。 |
| 13 | `DarkTitlebarTest` | `test_calls_dwm_with_attribute_20` | 覆盖「深色标题栏：无句柄不动，非 Windows 不动，异常只留痕」：calls dwm with attribute 20 |
| 14 | `DarkTitlebarTest` | `test_dwm_error_is_swallowed_with_trace` | DWM 不可用（旧系统）只留痕：不能因此起不了窗。 |
| 15 | `DarkTitlebarTest` | `test_no_handle_is_noop` | 覆盖「深色标题栏：无句柄不动，非 Windows 不动，异常只留痕」：no handle is noop |
| 16 | `DarkTitlebarTest` | `test_non_windows_is_noop` | 覆盖「深色标题栏：无句柄不动，非 Windows 不动，异常只留痕」：non windows is noop |
| 17 | `DragTopTest` | `test_non_windows_and_monitor_failure_do_not_snap` | 覆盖「A class whose instances are single test cases」：non windows and monitor failure do not snap |
| 18 | `DragTopTest` | `test_top_edge_uses_pointer_monitor_native_coordinates_and_top_taskbar` | 覆盖「A class whose instances are single test cases」：top edge uses pointer monitor native coordinates and top taskbar |
| 19 | `MaximizedBoundsTest` | `test_missing_native_is_noop` | 覆盖「最大化边界取工作区；非 Windows 与无 native 都直接返回」：missing native is noop |
| 20 | `MaximizedBoundsTest` | `test_non_windows_is_noop` | 覆盖「最大化边界取工作区；非 Windows 与无 native 都直接返回」：non windows is noop |
| 21 | `MaximizedBoundsTest` | `test_sets_bounds_from_screen` | 覆盖「最大化边界取工作区；非 Windows 与无 native 都直接返回」：sets bounds from screen |
| 22 | `MaximizedBoundsTest` | `test_winforms_error_is_swallowed_with_trace` | 缺 WinForms 或取屏幕失败只留痕：最大化贴边不是启动必需品。 |
| 23 | `PointerIntTest` | `test_ctypes_pointer_uses_to_int64` | ctypes 指针的 int() 会抛，必须走 ToInt64()。 |
| 24 | `PointerIntTest` | `test_none_is_zero` | 覆盖「句柄值归一：pywebview 给的是 ctypes 指针，也可能是 None」：none is zero |
| 25 | `PointerIntTest` | `test_plain_int_passthrough` | 覆盖「句柄值归一：pywebview 给的是 ctypes 指针，也可能是 None」：plain int passthrough |
| 26 | `TaskbarMinimizeTest` | `test_adds_native_capabilities_preserves_other_flags_and_refreshes_without_activation` | 覆盖「A class whose instances are single test cases」：adds native capabilities preserves other flags and refreshes without activation |
| 27 | `TaskbarMinimizeTest` | `test_existing_capabilities_are_preserved_and_cache_still_refreshed` | 覆盖「A class whose instances are single test cases」：existing capabilities are preserved and cache still refreshed |
| 28 | `TaskbarMinimizeTest` | `test_missing_handle_and_non_windows_do_not_call_win32` | 覆盖「A class whose instances are single test cases」：missing handle and non windows do not call win32 |
| 29 | `TaskbarMinimizeTest` | `test_native_failures_report_error_instead_of_claiming_success` | 覆盖「A class whose instances are single test cases」：native failures report error instead of claiming success |
| 30 | `TaskbarMinimizeTest` | `test_real_hidden_window_preserves_borderless_geometry` | 覆盖「A class whose instances are single test cases」：real hidden window preserves borderless geometry |
| 31 | `TaskbarMinimizeTest` | `test_zero_previous_style_is_valid_when_last_error_is_zero` | 覆盖「A class whose instances are single test cases」：zero previous style is valid when last error is zero |
| 32 | `WindowHandleTest` | `test_handle_present` | 覆盖「从窗口对象取原生句柄；任一层缺失都返回 0 而不是抛」：handle present |
| 33 | `WindowHandleTest` | `test_missing_handle` | 覆盖「从窗口对象取原生句柄；任一层缺失都返回 0 而不是抛」：missing handle |
| 34 | `WindowHandleTest` | `test_missing_native` | 覆盖「从窗口对象取原生句柄；任一层缺失都返回 0 而不是抛」：missing native |
| 35 | `WindowIconTest` | `test_load_failure_sends_nothing` | LoadImageW 返回 0（图标加载失败）时不发消息。 |
| 36 | `WindowIconTest` | `test_missing_icon_file_is_noop` | 覆盖「窗口图标：文件不存在或非 Windows 不动」：missing icon file is noop |
| 37 | `WindowIconTest` | `test_non_windows_is_noop` | 覆盖「窗口图标：文件不存在或非 Windows 不动」：non windows is noop |
| 38 | `WindowIconTest` | `test_sets_icon_twice_on_success` | 加载到图标后发两次消息：先设大图标再设小图标。 |
| 39 | `WindowIconTest` | `test_win32_error_is_swallowed_with_trace` | 图标设置失败只留痕：不能因为缺图标让窗口起不来。 |

## test_write_gate.py

共 22 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `WriteGateTest` | `test_already_reviewed_previews_commit_together` | 两份预览都先解锁，再连续提交：第二份不被第一份落盘挡下。 |
| 2 | `WriteGateTest` | `test_commit_consumes_id_once` | 提交凭 ID 且一次性：同一 ID 二次提交被拒。 |
| 3 | `WriteGateTest` | `test_commit_creates_parent_dirs` | 提交：目标父目录不存在时自动创建。 |
| 4 | `WriteGateTest` | `test_commit_missing_id_rejected` | 缺 confirm_id：提交被拒。 |
| 5 | `WriteGateTest` | `test_commit_without_confirm_rejected` | 预览后未确认即提交：被拒；确认后凭同一 ID 提交成功。 |
| 6 | `WriteGateTest` | `test_commit_without_preview_rejected` | 无预览直提交（伪造 ID）：被拒，文件不落盘；不产生记账。 |
| 7 | `WriteGateTest` | `test_consecutive_reviews_then_consecutive_commits` | 两个不同文件先各自 review_conclusion，再连续 commit_write，两份都落盘。 |
| 8 | `WriteGateTest` | `test_cross_file_review_gate` | 写后未 review 跨文件：被拒；review_done 后放行。 |
| 9 | `WriteGateTest` | `test_delete_allowed_when_reread_disabled` | 开关关闭：写完直接删不被拦。 |
| 10 | `WriteGateTest` | `test_delete_clears_reread_mark` | 删除提交：读过的路径被删后不再留下待重读标记。 |
| 11 | `WriteGateTest` | `test_diagnose_red_and_recovery` | 写坏语法 → 红灯回灌；修复后转绿。 |
| 12 | `WriteGateTest` | `test_full_four_steps` | 预览 → 确认 → 凭 ID 提交 → 重读：真实文件走通完整四步。 |
| 13 | `WriteGateTest` | `test_large_overwrite_flags_red` | 提交覆盖既有大文件（大幅缩水）：大删除红灯 + 报告回灌 red。 |
| 14 | `WriteGateTest` | `test_move_forgets_source_path` | 移动提交：源路径的待重读标记被销掉，再写源路径放行。 |
| 15 | `WriteGateTest` | `test_preview_does_not_write` | 预览：不落盘，返回字节数、存在标记与 confirm_id。 |
| 16 | `WriteGateTest` | `test_red_light_limits_scope` | 红灯未清时，改其他文件被拒（限面）。 |
| 17 | `WriteGateTest` | `test_reread_disabled_skips_mark_and_hint` | 开关关闭：写后不累积待重读，同路径再改放行，回执不带复核提醒。 |
| 18 | `WriteGateTest` | `test_reread_enabled_marks_and_hints` | 开关打开：写后累积待重读，同路径再改被拒，回执带复核提醒。 |
| 19 | `WriteGateTest` | `test_reread_required_before_second_edit` | 写后未重读前再次提交：被拒；重读后放行。 |
| 20 | `WriteGateTest` | `test_web_fetch_out_file_goes_through_preview` | web_fetch 的 out_file 属于写路径：预览阶段不得落盘，commit 才写。 |
| 21 | `WriteGateTest` | `test_write_missing_content_rejected` | 缺 content：工具报错经管道结构化回灌。 |
| 22 | `WriteGateTest` | `test_write_missing_path_rejected` | 缺 path：工具报错经管道结构化回灌。 |

## test_write_path_keys_lifecycle.py

共 4 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `WritePathKeysLifecycleTest` | `test_drop_plugin_removes_skills_from_registry` | skills 工具由片段声明：装配后在注册表里，卸载后从注册表消失。 |
| 2 | `WritePathKeysLifecycleTest` | `test_gate_lookup_tracks_registry` | 覆盖「A class whose instances are single test cases」：gate lookup tracks registry |
| 3 | `WritePathKeysLifecycleTest` | `test_register_then_dispose_drops_tool_from_registry` | 工具的注册与撤销：注册后查得到，dispose 后查不到。 |
| 4 | `WritePathKeysLifecycleTest` | `test_resolve_uses_declared_keys_not_default_path` | 覆盖「A class whose instances are single test cases」：resolve uses declared keys not default path |

## test_write_path_tools.py

共 36 个用例。

| # | 类 | 方法 | 测试目标 |
|---:|---|---|---|
| 1 | `WritePathToolsTest` | `test_backup_mode_reflects_the_replace_mode` | `replace_in_file` 的 mode 要区分字面替换与行区间替换，不能一律写成工具名。 |
| 2 | `WritePathToolsTest` | `test_backup_of_a_patch_records_the_patch_diff` | 覆盖「六工具：正向提交 / 违规拒绝 / 门控联动」：backup of a patch records the patch diff |
| 3 | `WritePathToolsTest` | `test_backup_records_what_the_write_changed` | 写盘触发的备份要记下「这一版改了什么」。 |
| 4 | `WritePathToolsTest` | `test_cross_file_review_block` | 覆盖「六工具：正向提交 / 违规拒绝 / 门控联动」：cross file review block |
| 5 | `WritePathToolsTest` | `test_delete_file_dir_rejected` | 覆盖「六工具：正向提交 / 违规拒绝 / 门控联动」：delete file dir rejected |
| 6 | `WritePathToolsTest` | `test_delete_file_missing_is_already_absent` | 覆盖「六工具：正向提交 / 违规拒绝 / 门控联动」：delete file missing is already absent |
| 7 | `WritePathToolsTest` | `test_delete_file_to_recycle` | 覆盖「六工具：正向提交 / 违规拒绝 / 门控联动」：delete file to recycle |
| 8 | `WritePathToolsTest` | `test_edits_applies_all_in_order` | 批量字面替换：按顺序一次改完多处。 |
| 9 | `WritePathToolsTest` | `test_edits_are_sequential_not_parallel` | 后一条看得见前一条的结果：先 A→B 再把 B→C，最终应为 C。 |
| 10 | `WritePathToolsTest` | `test_edits_empty_list_rejected` | 空数组不是有效批量：拒绝而不是静默当成无事发生。 |
| 11 | `WritePathToolsTest` | `test_edits_rejects_mixing_with_literal_or_line_params` | edits 与 old_text / 行区间互斥，避免两套语义同时生效。 |
| 12 | `WritePathToolsTest` | `test_edits_rejects_top_level_replace_all` | 顶层 replace_all 在批量模式下不生效，必须拒绝而不是静默忽略。 |
| 13 | `WritePathToolsTest` | `test_edits_rejects_whole_batch_when_one_misses` | 任一条未命中整批拒绝，并指明是第几条；文件一个字节都不动。 |
| 14 | `WritePathToolsTest` | `test_file_ops_copy_and_overwrite_refused` | 覆盖「六工具：正向提交 / 违规拒绝 / 门控联动」：file ops copy and overwrite refused |
| 15 | `WritePathToolsTest` | `test_file_ops_source_missing_is_not_already_applied` | copy/move/rename：源不在一律 source_missing（ok=false），不得因目标已在改判。 |
| 16 | `WritePathToolsTest` | `test_file_undo_requires_path` | 覆盖「六工具：正向提交 / 违规拒绝 / 门控联动」：file undo requires path |
| 17 | `WritePathToolsTest` | `test_file_undo_restore_and_list` | 覆盖「六工具：正向提交 / 违规拒绝 / 门控联动」：file undo restore and list |
| 18 | `WritePathToolsTest` | `test_patch_commit_applies` | 覆盖「六工具：正向提交 / 违规拒绝 / 门控联动」：patch commit applies |
| 19 | `WritePathToolsTest` | `test_patch_context_mismatch_rejected` | 覆盖「六工具：正向提交 / 违规拒绝 / 门控联动」：patch context mismatch rejected |
| 20 | `WritePathToolsTest` | `test_patch_missing_target_rejected` | 覆盖「六工具：正向提交 / 违规拒绝 / 门控联动」：patch missing target rejected |
| 21 | `WritePathToolsTest` | `test_patch_outside_root_rejected` | 覆盖「六工具：正向提交 / 违规拒绝 / 门控联动」：patch outside root rejected |
| 22 | `WritePathToolsTest` | `test_patch_preview_stats_no_write` | 覆盖「六工具：正向提交 / 违规拒绝 / 门控联动」：patch preview stats no write |
| 23 | `WritePathToolsTest` | `test_patch_second_needs_review` | 覆盖「六工具：正向提交 / 违规拒绝 / 门控联动」：patch second needs review |
| 24 | `WritePathToolsTest` | `test_read_write_slice_and_backup` | 覆盖「六工具：正向提交 / 违规拒绝 / 门控联动」：read write slice and backup |
| 25 | `WritePathToolsTest` | `test_replace_commit_applies` | 覆盖「六工具：正向提交 / 违规拒绝 / 门控联动」：replace commit applies |
| 26 | `WritePathToolsTest` | `test_replace_expected_mismatch_rejected` | 覆盖「六工具：正向提交 / 违规拒绝 / 门控联动」：replace expected mismatch rejected |
| 27 | `WritePathToolsTest` | `test_replace_line_mode` | 覆盖「六工具：正向提交 / 违规拒绝 / 门控联动」：replace line mode |
| 28 | `WritePathToolsTest` | `test_replace_old_absent_never_already_applied` | old 字面未命中一律 old_text_not_found；不得因 new 已在或删除语义改判。 |
| 29 | `WritePathToolsTest` | `test_replace_old_text_not_found` | 覆盖「六工具：正向提交 / 违规拒绝 / 门控联动」：replace old text not found |
| 30 | `WritePathToolsTest` | `test_replace_preview_no_write` | 覆盖「六工具：正向提交 / 违规拒绝 / 门控联动」：replace preview no write |
| 31 | `WritePathToolsTest` | `test_replace_same_text_already_applied` | 同值替换不得发空 diff 的 confirm_id。 |
| 32 | `WritePathToolsTest` | `test_replace_stale_file_rejected` | 覆盖「六工具：正向提交 / 违规拒绝 / 门控联动」：replace stale file rejected |
| 33 | `WritePathToolsTest` | `test_reread_block_before_second_write` | 覆盖「六工具：正向提交 / 违规拒绝 / 门控联动」：reread block before second write |
| 34 | `WritePathToolsTest` | `test_undo_backup_records_what_the_rollback_undid` | 回滚前的留档也要记 diff —— 否则"回滚"这一动作本身无迹可查。 |
| 35 | `WritePathToolsTest` | `test_write_file_same_content_already_applied` | 覆盖「六工具：正向提交 / 违规拒绝 / 门控联动」：write file same content already applied |
| 36 | `WritePathToolsTest` | `test_write_file_trailing_newline_only_shows_diff` | 仅差结尾换行时预览不得空 diff（splitlines 曾吃掉 \n）。 |

