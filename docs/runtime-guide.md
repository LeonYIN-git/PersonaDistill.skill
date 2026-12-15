# 人物对话与平台接入

先在可信人物目录里运行 personadistill validate --skill .，查看 config.json 的 target、interlocutor 和 scope。核实 consent.json 的用途。不要执行未知来源的程序。

## 先试两种检索

```bash
python retrieval.py "下午一起去吗" --style
python retrieval.py "建筑" --as-of 2024-05-01T00:00:00Z
```

第一条只看目标人物的语气样本，不能拿来证明过去发生过什么。第二条查截止时间以内的历史证据。两种检索都受来源授权、时期和排除范围限制。指定模拟日期时，两条命令用同一截止时间。

检索只在匹配时统一全半角和英文大小写。中文按字和相邻字对匹配，多字查询优先完整字对。系统会过滤部分口头填充词和寒暄，对部分喜好问句还会核对具体对象。可按名字、主题和原话搜索。排序参考核心时期、证据类型、可信度和指定对话对象。在预算允许时带上同段前一条、后两条及可用的同会话原始引用。初始权重未经真实人物评测。这是本地关键词检索，没有向量模型或通用指代消解。

## 聊天、分析、维护和评测

人物包的 SKILL.md 通过自然语言切换四种用途。日常聊天只展示正文。询问出处时，退出人物口吻并列出日期、说话者和证据。申请更正时，将反馈另存到包外，在蒸馏工程内新建版本。评测时使用独立工作区，不要把参考答案交给聊天模型。

| 环境 | 操作方式 |
| --- | --- |
| Codex 或能读取本地文件的助手 | 加载生成包 SKILL.md，按需执行可信的本地检索脚本。无需把蒸馏工程一起加载。 |
| GPT、DeepSeek 的聊天项目 | 提供 system_prompt.txt 和本轮已获准使用的检索结果。只上传文件无法保证平台能执行代码。 |
| Claude 或其他托管模型 | 将系统提示与证据数据分开，确认平台权限和传输授权。 |
| 本地模型、外部检索或 API | 用 Generic 或对应的平台格式，接入自己的可调用函数。检索和授权检查保留在本地。 |

五个适配器负责组织相同证据的消息格式，不管理密钥或调用远程服务。没有实测线上模型。使用下面的本地脚本可检查接口，默认返回固定的 Mock 提示。

```python
from pathlib import Path
from personadistill.runtime.context_builder import respond
from personadistill.runtime.session_manager import Session

skill = Path("workspace/persona-skill")
session = Session(skill)
result = respond(skill, "还喜欢做建筑模型吗？", session=session)
print(result["answer"]["text"])
```

自定义 provider 接收一份请求，返回包含非空 text 和 citations 消息编号数组的字典。程序检查结构和引用归属，无法证明每句话语义准确。模型获得时间过滤后的证据、最多两条语气样本、最近六条模拟上下文、说话者和本轮问题。连续使用同一个 Session 时，“后来呢”“为什么呀”等明确追问可沿用上一轮用户话题，不会将模型的回复当成证据。重启后重新确认话题。风格控制只提示长度、重复用词和语气词，不重写事实。

默认不保存模拟会话。Session(skill, persist=True) 在人物目录外的 sessions 中按清单哈希区分会话，反馈单独标记。
