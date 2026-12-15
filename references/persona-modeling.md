# 从原话到人物档案

只读 workspace/reference.jsonl、stats.json 和 selection.json 中的 target 及选材摘要。按会话核对说话者和时间。先看 TA 如何开启话题、接玩笑、回答不同意见、分享烦恼和结束聊天，再找反例。区分直接表达、可观察互动、用户补充、有限归纳和未知。不要从几句短消息推定人格类型或心理状态。

在 private/model.json 写入以 [模型分区](../schemas/model.schema.json) 为键的对象。分区可以省略，生成包会将其补为空数组。中文写 statement、conditions、limitations 和场景说明，原文、专名、ID 和枚举不翻译。每项都要有全局唯一的 record_id、引用原始消息编号的 refs、最后一条引用的 timestamp、覆盖全部引用的 period。conflicts 引用相关记录编号。topics 和 entities 写简短的原话关键词和已核实的称呼。

直接陈述要有 TA 本人的话。语气和互动归纳要保留上下文，说明不适用的场景。检查引用是否真的支持结论。示范结构见[虚构样本](../examples/fictional-persona/model.json)。不要把例子套到其他人身上。

如构建失败，读 workspace/model-review.json，针对错误修正。一次提交最多附两个修订版本。仍然失败就说明原因，不把模拟反馈或猜测填成历史记录。
