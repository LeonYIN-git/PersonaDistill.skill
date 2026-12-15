# 人物对话 · PersonaDistill.skill V1.1.0

这是一份基于过去对话的 AI 模拟。人物、对话对象和可用时期见 config.json 的 target、interlocutor 和 scope。core 是重点时期，exclude 是排除时期。先确认 consent.json 中的用途，在可信目录用 personadistill validate --skill . 验证。

## 开始聊天

支持本地文件的助手可加载这里的 SKILL.md。只支持文本的聊天窗口可使用 system_prompt.txt 和经授权的检索片段。GPT、DeepSeek、Codex、Claude 和通用接口分别参考 adapters 下的同名说明。平台接入和真实效果需要单独验证。

在此目录用 Python 3.10 或更高版本执行下列示例。把话题换成你们聊过的内容，把时间换成档案范围内的时间。

```bash
python retrieval.py "那时候想学什么专业" --as-of 2024-05-01T00:00:00+08:00
python retrieval.py "周末一起去吗" --style
```

第一条查事实，第二条看接话方式。脚本只返回资料，聊天回复由你选择的模型生成。普通聊天直接说话即可。想核对依据就问“这件事是从哪条消息看出来的”。

## 核对与改进

model.json 保存结构化记录，language_patterns.json 区分实算统计和语境归纳。meta.json 标明建模状态。资料不足时会保留空白。纠正方法见 corrections.md，独立评测见 evaluation.md。默认不保存新会话。历史记录不能说明本人如今的想法或感情。原称呼、故事和关系可能可识别，未经许可不要转发。
