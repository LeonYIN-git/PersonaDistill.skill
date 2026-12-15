# PersonaDistill.skill · 人物蒸馏

![License](https://img.shields.io/badge/License-MIT-blue)
![Language](https://img.shields.io/badge/Language-中文%20%7C%20English-blue)
![Status](https://img.shields.io/badge/Status-In%20Development-orange)
![Framework](https://img.shields.io/badge/Framework-Agent%20Skill-purple)

> 人会走远，时间会流逝，但那些曾经发生过的对话，或许可以用另一种方式被保存。

**有些人无法留在身边，但记忆可以。**

也许你记得，TA 很少回一句完整的“我马上就到”。消息总是分两次来。先是“到了”，过几秒又补一句“你人呢”。

也许你更想记住的，是同一个问题，隔了一年再问，TA 已经有了另一个答案。

PersonaDistill.skill 从经授权的历史对话中整理一个人说话的节奏、和你相处的方式、共同经历，以及那些随时间改变的想法。生成的人物 Skill 可以独立检索，也可以在有新证据时修正。

**Distill the patterns. Preserve the memories.**  
*Beyond linguistic imitation.*

[快速开始](docs/getting-started.md) · [微信资料准备](docs/data-preparation.md) · [人物对话](docs/runtime-guide.md) · [评测结果](docs/benchmark-results.md) · [English](README_EN.md)

V1.1.0 · LeonYIN-git · MIT · Python 3.10+

## 从一句话开始

> 你以后还是想学建筑吗

这是[原项目](https://github.com/LeonYIN-git/PersonaDistill.skill)里用来解释认知建模的问题。我们用虚构人物小屿的档案实际检索了三次，只改变截止日期。下面列出每次排在最前的观点所引用的[聊天原句](examples/fictional-persona/source/chat.jsonl)。

| 检索截止日期（UTC） | 当时能查到的原话 |
| --- | --- |
| 2023 年 12 月 1 日 | 嗯，我只想读建筑，喜欢做模型呀。 |
| 2024 年 5 月 1 日 | 有点犹豫，建筑模型好玩，熬夜就算了吧。 |
| 2025 年 1 月 1 日 | 林老师劝我读建筑，可我更想学城市生态。 |

第一句话里的坚定，第二句里的犹豫，第三句里老师的建议和小屿自己的倾向，都值得留下来。记录到这里，仍然不能断言小屿最终读了什么专业。

## 快速开始

### 交给能操作本地文件的 AI 助手

1. 打开完整项目中的 [PROMPT.md](PROMPT.md)，让助手开始人物蒸馏。可以创建过去某个时期的自己、熟悉的人或虚构人物，也可以检查已有 Skill。
2. 提供已获授权的聊天资料。微信记录可用 [TraceMemo（迹忆）](https://github.com/Wxw-Gu/TraceMemo) 导出 JSON 或 CSV。先核对发送者和时间。保留短句、换行、表情、原称呼和连续消息。
3. 确认想保留谁、哪段时间、和谁聊天、在哪个平台使用。默认快速模式（Quick）只问缺失信息。引导模式（Guided）可以逐步看选材、证据和效果。高级模式（Advanced）可直接改 YAML 和建模记录。
4. 打开生成包里的 [SKILL.md 示例](examples/fictional-persona/generated-skill/SKILL.md) 看人物如何接话。想知道依据时，可以追问“这件事是从哪句话看出来的”。更正事实时请附上原始记录。

### 先试试虚构样例

在解压后的工程根目录激活 Python 3.10+ 虚拟环境。安装依赖后即可离线运行。下面两次查询分别查当时的观点和接话方式，不调用模型。

```bash
python -m pip install ".[dev]"
personadistill retrieve --skill examples/fictional-persona/generated-skill --query "你以后还是想学建筑吗" --as-of 2024-05-01T00:00:00Z
personadistill retrieve --skill examples/fictional-persona/generated-skill --query "一起去看鸟？" --style
```

### 用自己的资料

在独立的私有文件夹运行 personadistill init，再按[普通用户指南](docs/getting-started.md)填写配置。默认保留称呼和前后对话。填写 interlocutor 可优先参考 TA 跟你的互动。若要把标识符换成代号，可以将 anonymize 设为 true。

建模助手只读参考集，按[中文建模协议](references/persona-modeling.md)整理证据。省略 --model 时，依然可以检索原始消息、查看统计，缺少依据的语义模块会留空。模拟对话需要能够生成文本的模型。

## 中文聊天怎么处理

- **保留短句。** “嗯”“嗯？”和“嗯嗯”都保留。查语气时可以看这些样本。日常问候不会因为一个常见字就带出一段往事。
- **把一句话放回前后文。** 参考同一段对话中的邀请、回应和后续补充。明确引用的原消息会一起核对。口语追问“后来呢”可以沿用当前会话上一轮的问题。
- **看 TA 在什么场合这样说。** 统计句尾语气词、常见笑声、表情标记、重复片段、连发与中英混用。反话、玩笑、方言和亲疏程度需要结合场景判断。
- **保留时间变化。** 查历史时先过滤日期，再对照原文、转述和不同立场。模拟里的新经历不会自动进入历史档案。

## 认知建模与跨模型使用

| 想了解什么 | 在人物包里看哪里 |
| --- | --- |
| TA 当时怎么想，后来变了吗 | beliefs.json、belief_timeline.json |
| 是喜欢、考虑过，还是已经作了选择 | preferences.json、decision_patterns.md |
| 谁给过建议，TA 有没有采纳 | influence_network.json |
| 你们共同经历了什么 | relationship_memory.md、social_network.json |
| TA 平时怎么说、怎么回应 | language_patterns.json、interaction_patterns.md、emotional_patterns.md |
| 依据是哪条消息 | source_index.json、examples_extended.jsonl |

GPT、DeepSeek、Claude、Codex 和 Generic 共用同一份历史证据。加载方式见[运行指南](docs/runtime-guide.md)。只支持聊天的平台需要手动提供获准使用的检索片段。项目没有内置付费服务、向量检索或多媒体解析。

## 完整复现

在干净的工程副本中继续执行。已有结果不会被覆盖。新人物包位于 examples/fictional-persona/workspace/persona-skill。

```bash
personadistill inspect --input examples/fictional-persona/source
personadistill prepare --config examples/fictional-persona/config.yaml
personadistill stats --input examples/fictional-persona/workspace
personadistill build --config examples/fictional-persona/config.yaml --model examples/fictional-persona/model.json
personadistill validate --skill examples/fictional-persona/workspace/persona-skill
personadistill retrieve --skill examples/fictional-persona/workspace/persona-skill --query "建筑" --as-of 2024-05-01T00:00:00Z
personadistill mock --skill examples/fictional-persona/workspace/persona-skill --query "一起去看鸟？"
personadistill privacy-scan --path examples/fictional-persona/workspace/persona-skill
personadistill package --skill examples/fictional-persona/workspace/persona-skill
personadistill benchmark --config benchmark/benchmark.yaml
python -m pytest -q
```

本地 91 项测试通过。虚构样例选入 18 条参考消息，验证了 36 个运行文件。A–E 五组 Mock 生成 30 份输出和 60 组盲评配对。人工评分、真实 LLM 评测和线上跨平台验证尚未运行。TraceMemo 的字段映射仅用虚构样本测试，真实导出兼容性待验证。

[项目架构](docs/architecture.md) · [PersonaSpec 1.0](docs/personaspec.md) · [命令手册](docs/cli-reference.md) · [评测方法](docs/evaluation-methodology.md) · [已知限制](docs/limitations.md)

## 隐私与伦理

只使用经过授权的资料。默认会遮盖部分联系方式，但姓名、故事和人物关系仍然可能被识别。软件无法证明授权真实性，也无法彻底匿名化个人经历。撤回只影响在本地登记的派生文件，已经传播的副本需要单独处理。详见[数据治理](docs/data-governance.md)。

人物 Skill 是历史表达的 AI 模拟，不能替本人表达现在的感情或意愿。请勿用于冒充、欺骗、骚扰或跟踪。提交问题或改进建议时请使用虚构样本。

## 致谢与许可

感谢[前任.skill](https://github.com/therealXiaomanChu/ex-skill)对人物风格蒸馏的探索，感谢 [TraceMemo（迹忆）](https://github.com/Wxw-Gu/TraceMemo) 提供的微信历史聊天导出能力。第三方项目遵循各自的许可证。

[MIT License](LICENSE) · [LeonYIN-git](https://github.com/LeonYIN-git)

*我们无法让时间倒流，但可以认真保存那些曾经发生过的故事。*
