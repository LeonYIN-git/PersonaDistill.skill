# 中文聊天与微信导出

把已获准使用的文件放进独立的 data/ 目录。优先 JSON 或有表头的 CSV。无需把每句话改写成完整句子。“嗯”“哈哈”和连发几条的原始顺序都值得保留。

## 常见表头

程序优先采用 mapping 中显式指定的列，其次采用规范字段，最后识别下列中文别名。如果多个中文候选列值不同，会提示手动指定。不要把群名片、被引用者或对方的备注误作发送者。

| 规范字段 | 可以识别的表头 |
| --- | --- |
| speaker_id | 发送者、发言人、发送人、说话者 |
| timestamp | 时间戳、发送时间、时间 |
| content | 消息内容、正文、内容、消息正文 |
| conversation_id | 会话ID、会话编号、会话id、会话 |
| message_id | 消息ID、消息编号、消息id |
| message_type | 消息类型、类型 |
| reply_to | 回复消息ID、引用消息ID、回复编号 |

以下是虚构 CSV 示例。

```csv
消息ID,会话,发送者,发送时间,消息内容,回复消息ID
1,甲班,阿青,2025年3月4日 下午2:05,走不走,
2,甲班,小白,2025/3/4 14:08,等我下[捂脸],1
```

JSON 接受数组或 messages、消息列表 下的数组。JSONL 每行一个对象。TXT 每行依次为时间、会话、发送者、正文，用制表符分开。支持 UTF-8、带 BOM 的 UTF-8 和带 BOM 的 UTF-16。其他编码先转成 UTF-8。暂不直接解析 HTML、Markdown 资源包、截图、语音或 PDF。

## TraceMemo（迹忆）

按 [TraceMemo 导出指南](https://github.com/Wxw-Gu/TraceMemo/blob/main/docs/user-guide/export.md)选择有权访问的会话并导出 JSON 或 CSV。内置 HTML 资源 ZIP 不在支持范围内。公开说明没有约定统一的消息字段，实际导出兼容性待验证。请查看本机实际列名。以下嵌套格式完全虚构，只用来演示映射。

```json
{"export":{"rows":[{"who":{"name":"甲"},"when":1700000000000,"body":"好呀","room":"c1","key":"m1","kind":"text","parent":null}]}}
```

```yaml
mapping:
  records: export.rows
  speaker_id: who.name
  timestamp: when
  content: body
  conversation_id: room
  message_id: key
  message_type: kind
  reply_to: parent
```

对 CSV 使用实际列名，省略 records。一次导入共享一套映射。执行 personadistill inspect --input data --config config.yaml，核对人物、日期、消息类型、回复和数量。不同文件中的同一会话应使用相同编号。原始消息编号应全局唯一。

## 时间与筛选

- 支持带时区的 ISO 时间、Unix 秒或毫秒，以及上方中文日期和斜杠日期。没有时区的消息采用 timezone，默认 Asia/Shanghai。配置中的起止时刻请用带时区、带引号的 ISO 字符串。缺少具体日期或时间、“昨天”、夏令时歧义、说话者未知等情况默认隔离，missing 设为 error 时停止。
- 单文件和 ZIP 单成员上限 32 MiB，累计解压不超过 64 MiB，每个 ZIP 最多 256 项，压缩比上限 200 倍。禁止嵌套 ZIP、路径穿越、加密项和符号链接。成员仅在内存中处理。
- 统一 NFC 和首尾空白。相同内容而编号不同的独立消息保留。缺少编号时按会话、发送者、时间、正文、类型和回复计算指纹，保留单文件中的重复次数。相同文件只处理一次。
- 默认按完整会话以种子 42 划分 80%、10%、10%，累积边界四舍五入，至少留一个参考会话。小数据可能没有独立保留集。参考集按间隔超过 30 分钟、超过 12 轮或同一人超过 8 条连发切分。

## 中文统计怎么读

消息长度按 Unicode 码点计，短句为不超过 8 个字符。words 统计单个汉字、英文字母串和数字串，不代表中文分词或模型 Token。hours_utc 按 UTC 小时统计。missing_rate 是隔离量除以导入量。

question_ratio 只统计含问号的消息。question_cue_ratio 还匹配“去不去”“几点”“吗”等线索，可能把“我看能不能去”这样的陈述也计入。final_particles 统计句尾语气词，laugh_forms 区分笑声写法，chat_symbols 记录部分表情码点和方括号标记。unpunctuated_ratio 表示未以指定标点结束的比例。recurring_fragments 取跨至少两条消息出现的二至四字片段，最多列出 30 个。片段可能跨越词界，不能直接认定为口头禅。语气、反话和情绪都需要人工结合原话判断。
