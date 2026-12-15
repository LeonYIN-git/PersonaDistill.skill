# 同一份证据，适配不同平台

原生助手读人物包 SKILL.md。可信本地环境可以运行检索脚本。聊天项目没有工具时，只提供 system_prompt.txt 和本轮已核准的片段。API 或本地模型可通过 runtime.context_builder.respond 接入。外部检索时尽量留在本机，只传获准传输的内容。

GPT 注意避免客服式总结。DeepSeek 注意区分推测和已知事实。Claude 保持话题衔接。Codex 区分日常聊天与文件维护。通用模型分隔指令与数据。实际消息格式见 [运行指南](../docs/runtime-guide.md)。不同平台不能添加各自的人物事实。未实测的平台不承诺效果。
