# PersonaDistill.skill V1.1.0 实施报告

2026-12-15 · LeonYIN-git · MIT · PersonaSpec 1.0

## 交付范围

本次在[原版交互式蒸馏向导](https://github.com/LeonYIN-git/PersonaDistill.skill/tree/901466cf6bbef9feaec3ae62b8ecec3125b00f11)的基础上，将人物蒸馏拆成中文向导、离线处理流水线、证据提交协议、独立运行包和评测工具。原版十二阶段交互合并为默认快速流程，保留引导和高级选项。

[普通用户指南](docs/getting-started.md) · [中文说明](README.md) · [英文说明](README_EN.md) · [完整规范](docs/personaspec.md) · [预生成示例](examples/fictional-persona/generated-skill/README.md)

## 中文优化

原仓库 README、PROMPT 和 LICENSE 的 Git blob 前缀分别为 f26f229、8ce469f 和 02e1c03。根目录 README.md 和 README_CN.md 为同一中文内容。中文版提示词覆盖启动、人物蒸馏、生成的系统指令、五个平台、十二份阶段指南和评测指令。项目名、JSON 字段及枚举、CLI 参数和英文技术规范保持稳定。

新增 26 项中文回归用例，包括字段冲突、中文日期、上下午时间、语气和表情、全角英文、问候、对象误匹配、追问、平台指令和三个历史截止点。实测定位并修正“喜欢吉他”误召回其他偏好及单字“想”令旧观点排序过高。中文统计增加句尾、笑声、重复片段、表情、未加末尾标点比例和问句线索。默认检查时区与模板统一为 Asia/Shanghai，可显式覆盖。人物包未变更版本号，旧草稿包可能因模板和统计校验失败，建议用原资料在新目录重建。中文检索为词面规则，无法全面识别谐音、反讽、方言或省略的主语。

## 实际实现

| 部分 | 交付与边界 |
| --- | --- |
| 启动和渐进加载 | PROMPT.md、SKILL.md、配置模板和 12 份按需参考。Quick 和 Guided 由有文件能力的 Agent 执行，Advanced 提供 YAML 和 12 个 CLI 子命令。 |
| 数据处理 | 有界 ZIP、文本导入、字段映射、时区、隔离、去重、整会话划分、对话分段和实算统计。字符和简单词频有独立定义。 |
| 建模与校验 | 23 份 JSON Schema、10 个语义分区、引用和历史范围校验、候选修复、统计重算、哈希、文件白名单和泄漏检查。生成失败时不提交无效档案。 |
| 人物体验 | 默认保留原称呼、关系和日常细节。指定 interlocutor 可提高相关对话权重。返回相邻轮次与原文证据，独立 --style 可取目标说话者示例。普通聊天展示自然回复，引用另留核查。可选匿名化标识符。 |
| 运行时 | 独立标准库检索、时间截止、风格提示、五种适配格式、Mock、可调用 Provider 和独立模拟会话。生成的人物目录共 36 个文件。 |
| 治理 | 授权声明、来源清单、联系方式和部分敏感模式遮盖、文本扫描、留存天数、默认预览、确认后撤回已登记派生文件，并在同一工作目录阻止相同来源再次进入。 |
| 评测 | A–E 组、每题多次采样、输入记录、九维量表、匿名配对、人工评分导入、逐条事实核查表和评分者精确一致率。 |

## 实测与复现

本地验证环境为 macOS arm64，CPython 3.15.2。隔离虚拟环境中使用 pytest 9.2.0、Ruff 0.17.7、jsonschema 4.26.0、referencing 0.37.0、PyYAML 6.0.5、tzdata 2026.6。项目声明 Python 3.10+。首次安装需取得依赖，项目操作没有调用线上模型。

在虚拟环境中安装依赖后执行以下命令。数据演示需干净副本。完整 CLI 调用顺序见 [README](README.md)。

```bash
python -m pip install ".[dev]"
ruff format --check .
ruff check .
python -m pytest -q
personadistill prepare --config examples/fictional-persona/config.yaml
personadistill build --config examples/fictional-persona/config.yaml --model examples/fictional-persona/model.json
personadistill validate --skill examples/fictional-persona/workspace/persona-skill
personadistill package --skill examples/fictional-persona/workspace/persona-skill
personadistill benchmark --config benchmark/benchmark.yaml
```

- 最终 pytest 通过 91 项，失败 0 项。Ruff 检查及格式检查通过。两个 Skill 入口均通过本地 skill-creator 的 quick_validate 检查。另验证了独立安装、CLI、脱离原工程运行检索、实际压缩及虚构包重建一致性。
- 29 条虚构输入中，2 条隔离，1 条重复，2 条时间过滤，剩余 18 条参考、2 条开发、4 条测试。参考集含目标人物 10 条。测试答案未出现在示例运行包或 Mock 请求中。
- Mock 使用 5 组、2 题、每题每组 3 次，得到 30 份上下文和输出、30 张匿名卡、60 组配对。人工评分逻辑只用虚构评分单测试。真实 LLM、真人盲评、线上跨模型效果均为 **Not Run**。
- 中间发现并修复了样例证据时段不完整、匿名说话者不易辨认、CLI 缩进超预算和评分表模块迁移后的路径错误。增加了相邻轮次、动态截止、可选匿名化、安装包与安全撤回等回归验证。没有为通过检查删除失败测试。

## 部分实现与尚未验证

1. 已阅读 [TraceMemo 项目说明](https://github.com/Wxw-Gu/TraceMemo) 和[导出指南](https://github.com/Wxw-Gu/TraceMemo/blob/main/docs/user-guide/export.md)。文档列出 JSON、CSV 导出，内置 ZIP 面向 HTML 资源。使用可配置字段路径和虚构样本，真实导出兼容性待验证。没有复制第三方实现。
2. 语义归纳通过 Agent 或人工提交，CLI 本身不会凭空创作观点。没有内置付费模型、向量检索、微信数据库读取、HTML、截图或语音处理。GPT、DeepSeek、Claude、Codex、Generic 已测本地消息结构和 Provider 接口，未登录任何平台做真实对话验证。
3. CI 文件已编写，计划覆盖 Linux、Windows、macOS 和 Python 3.10、3.13。运行状态见 [GitHub Actions](https://github.com/LeonYIN-git/PersonaDistill.skill/actions)。未做大规模吞吐或对抗安全审计。
4. 默认识别性高于哈希模式。姓名、故事、地名和关系可能直接留在生成包。即使选择匿名化，正文也可能保留人物线索。软件不能证明授权、完全消除身份线索、验证观点语义或远程清除副本。留存天数供人工复核，无后台自动删除。模拟不能代表真实人物当前思想和感情。
5. 泄漏检查会保守拦截与测试答案相同的常用短句，无法保证识别改写或间接暗示。小样本可能没有独立测试会话。可检索范围不限制直接读取整个包的人，必要时按更窄范围重新构建。

后续优先使用获准、预清理的真实 TraceMemo 样本建立版本化映射，在 CI 矩阵上复验，再使用独立评审员和授权模型评测不同人物与历史时段。所有实测数字仅描述软件行为。

## 仓库变更

相对于 901466c，更新首页、启动提示词和忽略规则，保留 MIT 许可证及原始提交历史。新增的工程文件包含源码、说明、Schema、模板、虚构样例、评测、测试和 CI。私人工作区、会话和本地生成的 ZIP 不纳入源码仓库。

可用以下命令查看这一版所涉及的文件。若已有后续提交，请将 HEAD 换成相应的版本提交。

```bash
git diff --name-status 901466c HEAD
```
