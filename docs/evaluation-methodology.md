# 评测方法

按[首页](../README.md)生成虚构人物包，执行 personadistill benchmark --config benchmark/benchmark.yaml。每次使用独立输出目录。CLI 只执行 Mock。另获授权后可调用 personadistill.benchmark.evaluate.run，传入配置路径 Path 和 provider 函数，函数接收请求以及 model、seed、temperature、max_tokens 参数。在 YAML 中填写模型名称，记录实际版本、解码设置和不支持的选项。

A 使用身份和普通模拟指令。B 增加三条参考原话。C 使用统计、人物、语言和行为记录。D 在 C 基础上增加检索对话。E 进一步补充结构化检索结果。各组保持相同问题、授权范围、预算和每轮种子。程序用测试集核对答案，不把答案放入生成请求。历史原话只是可能回答之一。

contexts.jsonl 保存实际请求、参数与输出。run.json 保存配置。评审者只需获得 blind.jsonl、pairs.jsonl、rubric.json 和独立核查的证据摘要。private-key.json 单独保管。每题每轮产生十组匿名配对，措辞本身仍可能暴露实验分组。

## 人工盲评

各维度从 1 到 5 分，依次表示严重错误、明显偏差、好坏参半、轻微问题、充分符合证据且自然。资料不足时先标注待复核，不强行定分。逐条核查事实，使用实际输出标签。以下仅展示两种评分行的格式。

```jsonl
{"judge":"j1","label":"R00001","scores":{"linguistic_fidelity":3,"belief_accuracy":3,"preference_consistency":3,"behavioral_fidelity":3,"memory_accuracy":3,"temporal_consistency":3,"contextual_coherence":3,"naturalness":3,"hallucination_control":3},"claims":[{"text":"示例陈述","refs":[],"verdict":"unknown"}]}
{"judge":"j2","left":"R00001","right":"R00002","winner":"tie"}
```

配对必须取自同题同轮的 pairs.jsonl，winner 可写获胜标签或 tie。逐条事实的 verdict 可填 supported、unsupported、contradicted 或 unknown。无事实主张时用空数组。人工核实引用。使用 personadistill benchmark --config benchmark/benchmark.yaml --ratings private/ratings.jsonl 导入。

按组和维度求均值，配对获胜及平局另计。对同一标签同一维度或同一无序配对，比较每两位评审者的结果是否相同并求平均。没有重叠评分时输出 null。此一致率未校正偶然一致，不能当成人物还原率。
