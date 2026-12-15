# 生成与交付

完成语义复核后运行 personadistill build --config config.yaml --model private/model.json。没有语义记录可省略 --model，状态为 evidence_insufficient。核对 semantic_status 和模型报告，不交付验证失败的结果。

运行 personadistill validate --skill workspace/persona-skill。用 retrieve 和 --as-of 比较一次观点改变前后的证据。再试一句问候、一条共同记忆、一句“后来呢”和一个档案没提过的问题。核对称呼、接话和时间边界。

运行 personadistill privacy-scan --path workspace/persona-skill。人工核对人名和引文后运行 personadistill package --skill workspace/persona-skill。只向授权对象交付 persona-skill.zip。报告时段、筛选量、核心期覆盖、证据缺口、实际验证、平台用法和撤回限制。
