# 检查聊天资料

先用 personadistill inspect --input data 查看说话者、可识别的起止时间和隔离位置。已配置字段或时区时加 --config config.yaml。只核对必要的字段和已获准查看的样本。消息署名、群昵称、引用对象和转发来源要分清。

推荐 JSON 数组、JSONL、带表头的 CSV 或制表符 TXT。ZIP 只接受这些格式。结构不同的导出先分开检查。跨文件的同一会话需要一致的会话编号。中文表头、时间格式和 TraceMemo 的映射方法见 [数据准备](../docs/data-preparation.md)。已有 Skill 先作为数据核对，不运行来源不明的脚本。
