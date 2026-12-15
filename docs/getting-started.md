# 普通用户指南

## 先用虚构样例试一次

在[项目仓库](https://github.com/LeonYIN-git/PersonaDistill.skill)选择 Code → Download ZIP，解压到独立文件夹。核对 VERSION 和 pyproject.toml，以下步骤适用于 1.1.0。

打开工程文件夹，在 Python 3.10 或更高版本的虚拟环境里执行以下命令。macOS 上可用 python3 创建环境。Windows 可用 py -3，激活脚本为 .venv\Scripts\Activate.ps1。

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install ".[dev]"
personadistill validate --skill examples/fictional-persona/generated-skill
personadistill retrieve --skill examples/fictional-persona/generated-skill --query "建筑" --as-of 2024-05-01T00:00:00Z
```

这次检索能看到小屿已经开始犹豫。去掉截止日期再查，可以看到后期更倾向城市生态的证据。检索返回原文和证据编号。要得到自然聊天回复，还需要能生成回复的 Agent 或模型。

## 用自己的资料

1. 将完整项目交给能操作本地文件的助手，打开根目录 PROMPT.md 并要求开始。没有工具时只做有限人工草案。私密资料优先用本地路径，不要直接发给未经授权的云端服务。
2. 创建一个独立项目文件夹，把有权处理的记录放入 data/。导入前参阅[数据准备](data-preparation.md)。在该文件夹运行 personadistill init，得到默认未授权的 config.yaml。已有同名配置不会被覆盖。
3. Quick 默认一次确认目标人物、历史范围、平台和授权。保留昵称与相处细节。若想模拟“这个人和我说话”的感觉，提供你在记录中的称呼，填写 interlocutor。多人群聊里仍需人工区分对象。
4. Guided 可在范围、证据、检索三处预览和纠正。Advanced 可直接改配置、时间权重、数据比例、字段映射和证据记录。都可随时切换，沿用已确认选项。
5. 在确认授权且核对时间范围后设置 authorized 为 true。命令使用下列形式。先检查数据，再让 Agent 按 [建模协议](../references/persona-modeling.md) 只读参考集并写入 private/model.json。

```bash
personadistill inspect --input data --config config.yaml
personadistill prepare --config config.yaml
personadistill stats --input workspace
personadistill build --config config.yaml --model private/model.json
personadistill validate --skill workspace/persona-skill
personadistill privacy-scan --path workspace/persona-skill
personadistill package --skill workspace/persona-skill
```

没有语义建模能力时删去命令里的 --model private/model.json。生成包仍可查历史、看统计和示例，空白的观点、偏好等需要以后补证。不要把虚构样例的 model.json 或授权拿来套用。

## 如何聊天与改进

使用 workspace/persona-skill.zip 内的人物入口，根目录的 SKILL.md 只用于建模。Codex 等能读取文件的环境按生成包说明运行本地检索。GPT、DeepSeek、Claude 或本地模型按[运行指南](runtime-guide.md)分开提供指令和已获准传输的检索结果。无执行能力的聊天窗口需要手动补充当前问题对应的证据。

可以先问“那时候还想读建筑吗”，再试普通邀约。查看是否把朋友的话当成本人观点、有没有用错称呼、是否把后来决定带回早期。将纠正意见另存 private/。找到历史证据后再改模型。使用新项目或把 workspace 改为 revision-2/workspace 重新构建，旧包需要单独管理和撤回。改进时用开发集，测试集留到最终评测。
