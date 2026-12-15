# 命令手册 V1.1.0

执行 personadistill --help 查看命令，也可以在子命令后加 --help。全局参数 --log-level 放在命令前，可选 DEBUG、INFO、WARNING、ERROR。标准输出为 JSON。退出码 0 代表执行成功，1 表示数据或运行错误，2 表示用法错误。扫描成功仍可能发现隐私线索。配置内路径相对于配置文件，命令行路径相对于当前目录。

| 命令 | 参数与用途 |
| --- | --- |
| init | 在当前目录创建 config.yaml，不覆盖同名文件。 |
| inspect | --input 文件或目录。可加 --config 配置或 --timezone 时区。配置优先，默认 Asia/Shanghai。 |
| prepare | --config 配置。检查授权，保存划分结果、统计、筛选和隔离报告。 |
| stats | --input 工作目录。查看参考集统计和选材结果。 |
| build | --config 配置。可依次提供最多三个 --model 文件，第一份结构合格的记录进入泄漏检查。省略时保留空的语义分区。 |
| validate | --skill 目录。检查清单、统计、引用、历史范围和派生文件。 |
| retrieve | --skill 目录 --query 话题。可选 --as-of 带时区的时间、--top-k 数量、--budget 字符数。默认最多 6 条、5000 个 JSON 字符，不含终端换行。最小预算 2。--style 切换为语气示例，默认最多 2 条。 |
| mock | --skill 目录 --query 问题。可加 --as-of，测试平台组装，返回固定模拟提示。 |
| package | --skill 目录。校验后生成同级 ZIP，不覆盖现有包。 |
| benchmark | --config 评测配置。新评测需要新目录。--ratings JSONL 可导入评分。 |
| privacy-scan | --path 文件或目录。返回发现的位置和类型。 |
| revoke | --workspace 目录，默认 workspace。必填 --source-id 来源编号。默认 --dry-run 预览，--confirm 执行撤回。 |

完整默认值见[模板](../templates/config.yaml)。明确填写 input、target、scope 和 authorized。平台可选 generic、gpt、deepseek、claude 或 codex。interlocutor 可选，须为参考集中另一位说话者。工作目录位于配置文件所在目录下，末级必须叫 workspace。修订时使用新的相对路径，例如 revision-2/workspace。
