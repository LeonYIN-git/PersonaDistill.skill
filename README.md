# PersonaDistill.skill · 人物蒸馏

> 人会走远，时间会流逝，但那些曾经发生过的对话，或许可以用另一种方式被保存。

**有些人无法留在身边，但记忆可以。**

将一个人的历史聊天记录、语言习惯、共同经历、个人观点与行为特征，转化为一个结构化、可检索、可迭代、跨模型运行的 AI Persona Skill。

不止模仿 TA 的口头禅。

还原 TA 曾经的表达方式、聊天节奏、话题偏好、历史观点，以及那些藏在日常对话里的细节。

**Distill the patterns. Preserve the memories.**

**Beyond linguistic imitation.**

![License](https://img.shields.io/badge/License-MIT-blue)
![Language](https://img.shields.io/badge/Language-中文%20%7C%20English-blue)
![Status](https://img.shields.io/badge/Status-In%20Development-orange)
![Framework](https://img.shields.io/badge/Framework-Agent%20Skill-purple)

---

[项目介绍](#项目介绍) · [快速开始](#快速开始) · [微信聊天记录提取](#微信聊天记录提取) · [蒸馏原理](#蒸馏原理) · [认知建模](#认知建模) · [项目结构](#项目结构) · [效果示例](#效果示例) · [项目路线图](#项目路线图)

## 项目介绍

PersonaDistill.skill 是一个开源的、基于历史证据的通用 AI 人物蒸馏框架。

通过提供经过授权的历史聊天记录和人物资料，使用大语言模型进行深度分析，生成可独立调用、持续迭代的人物 Skill。

TA 可以是：

- 曾经喜欢过的人
- 很久没有联系的朋友
- 陪伴自己成长的人
- 过去某个时期的自己
- 一个虚构的人物

我们希望保存的不仅是文字本身，还有文字背后的表达习惯、互动方式、历史观点与共同记忆。

传统的人物模拟往往关注一个人如何说话，而 PersonaDistill.skill 尝试进一步研究一个人在历史记录中如何表达观点、如何权衡选择，以及如何与不同的人相处。

它不试图复制一个人的意识，而是基于可观察的历史证据，构建具有明确时间边界的人物模拟。

## 核心设计

| Module | Description |
| :--- | :--- |
| Persona Modeling | 人物特征与可观察行为模式 |
| Linguistic Modeling | 语言习惯、口头禅、断句及表达节奏 |
| Cognitive Modeling | 历史观点、个人偏好与决策方式 |
| Belief Timeline | 不同历史时期的观点变化 |
| Influence Modeling | 家庭、朋友及外部因素的已知影响 |
| Relationship Memory | 共同经历及历史互动 |
| Social Network | 人物关系与共同好友 |
| Temporal Anchoring | 还原特定历史时期的交流风格 |
| Contextual Retrieval | 按话题、人物和时间检索历史证据 |
| Style Controller | 根据语境调整回复长度与语言节奏 |
| Cross-Model Adapters | 针对不同大语言模型进行上下文适配 |
| Session Memory | 管理连续对话中的短期上下文 |
| Ground Truth Evaluation | 使用真实历史回复进行对照测试 |
| Continuous Refinement | 通过反馈及回归测试不断优化 |

以上为项目的核心架构设计，具体功能实现进度请参考 Roadmap。

## 快速开始

### Step 1 — 获取蒸馏 Prompt

下载本项目中的 `PROMPT.md`。

该文件用于指导大语言模型完成数据分析、人物建模、历史记忆提取及 Skill 生成。

### Step 2 — 准备原始材料

支持作为分析素材的资料包括：

- 微信、QQ 等历史聊天记录
- 经过授权的社交媒体内容
- 人物背景介绍
- 共同经历与时间线
- 用户提供的补充描述

建议使用 TXT、JSON、JSONL 或 Markdown 格式整理聊天记录。

微信聊天记录可以使用下文介绍的 TraceMemo 开源项目进行导出。

### Step 3 — 开始蒸馏

将 `PROMPT.md` 与相关资料交给支持文件分析及文件生成的大语言模型。

指定以下内容：

- 目标人物及说话者身份
- 原始资料的时间范围
- 希望保留的核心历史阶段
- 需要排除的时间段及内容
- 输出语言
- 目标运行平台
- 隐私及数据处理要求

模型应区分原始证据、用户补充、合理推断与未知信息，并生成结构化人物 Skill。

不能仅通过少量口头禅或人物标签推断目标人物的完整性格。

### Step 4 — 加载人物 Skill

根据所使用的平台，将生成的 Skill 导入支持相应能力的 AI 客户端。

| Platform | Deployment |
| :--- | :--- |
| ChatGPT | Project / 文件上下文 |
| Codex | Agent Skill |
| Claude Code | Agent Skill |
| DeepSeek | Prompt + 外部记忆 |
| OpenClaw | Agent Skill + 消息渠道 |
| Custom LLM API | 自定义上下文装配与检索 |

不同平台的文件读取能力、上下文长度、工具权限和检索机制有所不同，实际运行效果可能存在差异。

### Step 5 — 测试与纠正

使用独立保留的历史对话进行测试。

对比模拟回复与真实历史回复，检查：

- 语言风格是否自然
- 历史观点是否准确
- 人物关系是否混淆
- 共同经历是否存在虚构
- 回复是否符合指定历史阶段
- 不同模型之间的表现是否一致

将纠正记录保存到 `corrections.md`，并在后续版本中重新进行回归测试。

## 微信聊天记录提取

> 如果你们曾经说过的话还留在微信里，就不必从零开始整理记忆。

对于微信聊天记录的提取与整理，推荐使用第三方开源项目 **TraceMemo（迹忆）**。

### TraceMemo

TraceMemo 是一个本地优先的微信数据管理与 AI 分析工作台，提供聊天档案浏览、历史消息搜索及聊天记录导出等功能。

**GitHub Repository**

https://github.com/Wxw-Gu/TraceMemo

**Download**

https://github.com/Wxw-Gu/TraceMemo/releases

### 导出步骤

1. 下载并安装与本机操作系统兼容的 TraceMemo 版本。
2. 根据官方文档连接有权访问的本机微信聊天数据。
3. 选择目标联系人及需要分析的时间范围。
4. 优先选择 JSON 格式导出。
5. 检查导出文件的发送者、时间戳及消息内容。
6. 对私人信息进行必要的脱敏。
7. 将经过授权的资料与 PersonaDistill Prompt 一同提供给 AI。

### 推荐数据格式

| Format | Usage |
| :--- | :--- |
| JSON | 结构化分析与人物蒸馏，优先推荐 |
| JSONL | 语料检索、评测及模型训练 |
| Markdown | 人工阅读与上下文分析 |
| TXT | 通用聊天记录输入 |
| CSV | 消息统计及语言习惯分析 |

具体导出格式及系统兼容性以 TraceMemo 官方文档为准。

### 原始语料准备

建议尽可能保留：

- 消息发送者
- 原始时间戳
- 完整对话上下文
- 连续消息的断句方式
- 中英文混合表达
- 表情及语气词
- 具有代表性的历史事件
- 不同时间阶段的观点变化

不建议直接删除所有简短消息，因为这些消息也可能包含重要的语言节奏与互动特征。

应通过上下文分析进行筛选和降权，而不是仅根据字数删除语料。

> [!NOTE]
> TraceMemo 是独立的第三方开源项目，并非 PersonaDistill.skill 的内置组件。自动导入及格式转换功能属于后续开发计划。

> [!WARNING]
> 请勿提取无权访问的数据，也不要将原始聊天记录、数据库密钥或包含个人隐私的文件上传至公开 GitHub 仓库。

## 蒸馏原理

传统的人物模拟通常依赖一段 System Prompt。

PersonaDistill.skill 将人物建模拆分为七个相互独立又相互关联的层次。

```text
WeChat / Other Authorized Sources
                 │
                 ▼
       TraceMemo / Data Export
                 │
                 ▼
        Raw Conversation Data
                 │
                 ▼
     Cleaning & Timeline Analysis
                 │
                 ▼
         Persona Distillation
                 │
                 ├── 01. Persona Layer
                 ├── 02. Linguistic Layer
                 ├── 03. Cognitive Layer
                 ├── 04. Relationship Layer
                 ├── 05. Memory Layer
                 ├── 06. Retrieval & Runtime Layer
                 └── 07. Evaluation Layer
                 │
                 ▼
       Structured Persona Skill
                 │
                 ▼
       Cross-Model LLM / Agent
```

### 01 — Persona Layer

建立人物画像、可观察的行为倾向、互动特点和模拟边界。

### 02 — Linguistic Layer

分析词汇、口头禅、断句方式、回复长度、语言混用及不同场景下的表达习惯。

不机械重复高频词语，不强制所有回复具有相同的长度和结构。

### 03 — Cognitive Layer

提取历史记录中明确表达过的观点、兴趣、职业偏好和决策方式。

通过独立的观点时间线，记录一个人在不同阶段的态度变化。

对于互相矛盾的观点，保留原始证据及时间信息，而不是强行合并成一个固定的人格标签。

### 04 — Relationship Layer

建立共同经历、人物关系及社交网络。

记录有证据支持的家庭、朋友及外部环境对历史选择的影响。

不虚构第三方身份、私人关系或未表达过的动机。

### 05 — Memory Layer

将历史记忆和当前模拟会话分开管理。

支持指定历史阶段、时间截断、共同经历检索及短期上下文管理。

模拟过程中生成的内容不能自动成为真实历史记忆。

### 06 — Retrieval & Runtime Layer

根据当前话题、人物实体、时间范围及历史证据动态检索相关资料。

通过跨模型适配器和语言风格控制器，为不同模型提供尽可能一致的上下文。

### 07 — Evaluation Layer

建立独立的历史回复测试集和跨模型回归测试机制。

通过真实历史回复、用户反馈及数据一致性检查，持续评估模拟效果。

> [!NOTE]
> 本项目中的“蒸馏”指人物行为、历史观点与语言模式的提取及结构化建模，而非传统意义上的模型权重蒸馏或 Fine-tuning。

## 认知建模

### Cognitive Modeling — Beyond Linguistic Imitation

一个人不只是由口头禅和语言习惯构成。

PersonaDistill.skill 尝试通过历史记录回答以下问题：

- TA 曾经明确表达过哪些观点？
- TA 对不同事物有哪些偏好？
- TA 在面对选择时考虑过哪些因素？
- TA 的观点是否随时间发生变化？
- TA 如何回应新的信息？
- 哪些观点有直接历史证据，哪些仍然未知？

### Cognitive Modeling Modules

| File | Description |
| :--- | :--- |
| `beliefs.json` | 历史上明确表达过的观点 |
| `preferences.json` | 兴趣、专业、职业及其他偏好 |
| `decision_patterns.md` | 可观察的决策方式与权衡逻辑 |
| `influence_network.json` | 家庭、朋友及外部环境的已知影响 |
| `belief_timeline.json` | 不同时间的观点变化 |
| `ground_truth_tests.jsonl` | 真实历史回复与模拟回复的对照测试 |
| `retrieval.py` | 按话题、时间及证据相关性检索上述资料 |

### Evidence-Based Modeling

每一项历史观点应尽可能包含：

- 观点所属话题
- 观点内容
- 表达时间
- 原始证据引用
- 来源类型
- 适用历史阶段
- 是否存在矛盾或变化
- 证据可信程度

例如：

```json
{
  "topic": "university_major",
  "belief": "正在考虑建筑与城市规划专业",
  "timestamp": "2026-08-20",
  "source_type": "direct_statement",
  "source_id": "example-message-001",
  "confidence": "high",
  "historical_context": "university_application",
  "status": "historical_preference"
}
```

以上为虚构数据结构示例。

来源不同的资料不能被视为具有相同的事实可信度。

模型不能将推测、用户纠正或自行生成的内容伪装成目标人物的真实历史原话。

## 运行时架构

### Runtime Architecture

```text
User Message
     │
     ▼
Context & Intent Analysis
     │
     ▼
Evidence Retrieval
     ├── Historical Beliefs
     ├── Preferences
     ├── Decision Patterns
     ├── Belief Timeline
     ├── Relationship Memory
     └── Conversation Examples
     │
     ▼
Evidence & Timeline Validation
     │
     ▼
Session Context Assembly
     │
     ▼
Cross-Model Adapter
     │
     ▼
Style Control
     │
     ▼
LLM Inference
     │
     ▼
Persona Response
```

运行时优先确定历史事实及相关观点，再根据语境选择语言表达方式。

当历史资料不足时，应保留不确定性，而不是根据人物标签随意创造新的个人观点。

不同模型共享同一套人物资料，但可以使用不同的上下文装配策略。

## 项目结构

### GitHub Repository

```text
PersonaDistill.skill/
├── README.md
├── README_CN.md
├── LICENSE
├── .gitignore
├── PROMPT.md
├── CHANGELOG.md
│
├── templates/
│   └── persona-skill/
│
├── schemas/
│   ├── persona.schema.json
│   ├── beliefs.schema.json
│   ├── preferences.schema.json
│   ├── timeline.schema.json
│   └── examples.schema.json
│
├── adapters/
│   ├── gpt.txt
│   ├── deepseek.txt
│   ├── codex.txt
│   └── claude.txt
│
├── scripts/
│   ├── import_tracememo.py
│   ├── preprocess.py
│   ├── retrieval.py
│   ├── style_controller.py
│   ├── validate.py
│   └── evaluate.py
│
├── examples/
│   └── fictional-persona/
│
├── tests/
│   ├── test_retrieval.py
│   └── test_schema.py
│
└── docs/
    ├── architecture.md
    ├── data-preparation.md
    ├── distillation-guide.md
    ├── deployment.md
    ├── evaluation.md
    └── privacy.md
```

以上为项目目标结构，具体实现进度以仓库实际文件和 Roadmap 为准。

### Generated Persona Skill

每一次人物蒸馏将生成独立的人物 Skill 目录。

```text
persona-skill/
├── SKILL.md
├── README.md
├── config.json
├── meta.json
├── system_prompt.txt
│
├── persona.md
├── language_patterns.json
├── interaction_patterns.md
├── emotional_patterns.md
│
├── beliefs.json
├── preferences.json
├── decision_patterns.md
├── influence_network.json
├── belief_timeline.json
│
├── relationship_memory.md
├── social_network.json
├── session_memory.json
├── corrections.md
│
├── examples.jsonl
├── examples_extended.jsonl
├── examples_index.json
│
├── adapters/
│   ├── gpt.txt
│   ├── deepseek.txt
│   ├── codex.txt
│   └── claude.txt
│
├── retrieval.py
├── style_controller.py
│
├── benchmark.jsonl
├── ground_truth_tests.jsonl
├── evaluation.md
└── data_selection_report.md
```

### File Reference

| File | Description |
| :--- | :--- |
| `SKILL.md` | Agent Skill 入口及运行规则 |
| `README.md` | 人物 Skill 使用说明 |
| `config.json` | 统一运行参数、路径和时间边界 |
| `meta.json` | 版本及来源元数据 |
| `system_prompt.txt` | 通用运行提示词 |
| `persona.md` | 人物行为画像 |
| `language_patterns.json` | 条件化语言规则 |
| `interaction_patterns.md` | 场景互动模式 |
| `emotional_patterns.md` | 可观察的情绪表达方式 |
| `beliefs.json` | 历史观点数据库 |
| `preferences.json` | 个人偏好数据库 |
| `decision_patterns.md` | 决策行为建模 |
| `influence_network.json` | 已知外部影响网络 |
| `belief_timeline.json` | 观点变化时间线 |
| `relationship_memory.md` | 共同经历及关系记忆 |
| `social_network.json` | 社交实体及关系网络 |
| `session_memory.json` | 短期会话状态 |
| `corrections.md` | 用户纠正与冲突处理记录 |
| `examples.jsonl` | 核心历史对话参考 |
| `examples_extended.jsonl` | 扩展历史对话参考 |
| `examples_index.json` | 语料索引及分层统计 |
| `adapters/` | 不同模型的运行适配规则 |
| `retrieval.py` | 多维度历史证据检索 |
| `style_controller.py` | 回复节奏及表达形式控制 |
| `benchmark.jsonl` | 通用场景回归测试 |
| `ground_truth_tests.jsonl` | 独立真实历史回复测试 |
| `evaluation.md` | 评测结果及已知局限 |
| `data_selection_report.md` | 数据筛选、来源及统计报告 |

每个人物 Skill 都应拥有独立的资料、时间范围、版本信息和行为规则。

## 效果示例

以下为虚构示例，仅用于展示项目设计目标。

### User

> 你以后还是想学建筑吗

### 普通 AI

> 我对建筑设计依然很感兴趣，不过也会考虑其他专业的发展机会。

### 仅语言风格模拟

> 是吧  
> 我还是挺喜欢建筑的

### PersonaDistill.skill — Cognitive Modeling

> 其实也没那么坚定了  
> 建筑我还是喜欢的  
> 但之前去实习感觉和我想象的不太一样  
> 现在也在考虑城市规划吧

真正重要的不只是语言形式，而是表达方式、语境、历史观点以及个人经历之间的一致性。

上述回复仅在相应观点与经历具有历史资料支持时，才应作为人物模拟输出。

## Cross-Model Compatibility

PersonaDistill.skill 采用统一的人物知识库和独立的模型适配器。

```text
Shared Persona Knowledge
          │
          ├── GPT Adapter
          ├── DeepSeek Adapter
          ├── Codex Adapter
          └── Claude Adapter
```

模型适配器负责调整：

- 上下文装配方式
- 文件读取顺序
- 历史样本加载策略
- 指令组织方式
- 回复长度控制
- 风格稳定性

同一个 Skill 在不同模型上的输出并不必然相同。

项目将通过统一检索机制和独立测试集，尽可能降低跨模型表现差异。

## Evaluation · 人物模拟评测

PersonaDistill.skill 不将语言相似度作为唯一评价指标。

| Metric | Description |
| :--- | :--- |
| Linguistic Fidelity | 语言及断句风格 |
| Belief Accuracy | 历史观点准确性 |
| Preference Consistency | 个人偏好一致性 |
| Behavioral Fidelity | 可观察的行为相似性 |
| Memory Accuracy | 共同经历记忆准确性 |
| Temporal Consistency | 历史时间边界一致性 |
| Contextual Coherence | 多轮对话连贯性 |
| Cross-Model Stability | 跨模型表现稳定性 |
| Hallucination Control | 对虚构事实及错误推断的控制 |

Ground Truth 测试集应与运行时参考语料隔离，避免模型直接读取测试答案。

真实回复只是某个历史场景中的一次实际表达，并不是该人物面对相似问题时唯一可能的正确回答。


## 隐私与伦理

PersonaDistill.skill 仅用于合法、经授权的人物风格建模、个人回忆及 AI 技术研究。

- 不使用未经授权的私人资料。
- 不用于冒充真实人物、欺骗、骚扰或跟踪他人。
- 不公开包含个人隐私的原始聊天语料。
- 不将模型生成的内容视为真实人物的思想、感情或意愿。
- 不将模拟过程中产生的虚构记忆混入真实历史档案。
- 对生成的人物模拟保留明确的 AI 标识。
- 优先采用本地数据处理与最小必要信息原则。
- 尊重相关人员撤回授权及要求停止使用其资料的权利。

**AI 可以模拟历史表达，但无法复制一个人的意识，也无法替代真实的人际关系。**

## Contributing

欢迎对 AI Agent、人物建模、RAG、Prompt Engineering 及模型评测感兴趣的开发者参与本项目。

欢迎通过 Issues 或 Pull Requests 提交：

- 功能建议
- Prompt 优化
- 跨模型适配方案
- 数据结构优化
- 检索算法优化
- Bug Reports
- 文档改进

请勿在 Issues 或 Pull Requests 中提交真实人物的私人聊天记录。

## Acknowledgements

本项目受到以下开源项目的启发与帮助：

| Project | Contribution |
| :--- | :--- |
| [前任.skill](https://github.com/therealXiaomanChu/ex-skill) | 人物风格蒸馏与 Agent Skill 的设计理念 |
| [TraceMemo（迹忆）](https://github.com/Wxw-Gu/TraceMemo) | 微信历史聊天记录提取与结构化导出 |

PersonaDistill.skill 尝试将人物蒸馏的理念进一步扩展到通用人物建模、历史观点提取、上下文记忆、跨模型适配及可重复的评测机制。

感谢所有推动 AI Agent、LLM 与开源技术发展的开发者。

## License

This project is licensed under the MIT License.

第三方项目遵循其各自的许可证。

---

<div align="center">

### PersonaDistill.skill

**From conversations to personas.**

**Beyond linguistic imitation.**

从对话中提取表达，从时间中保存记忆。

*我们无法让时间倒流，但可以认真保存那些曾经发生过的故事。*

Made by [LeonYIN-git](https://github.com/LeonYIN-git)

</div>
