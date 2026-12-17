"""yuanji.converge v1.0.0 参考实现：收敛归一。"""

def converge(sources, priority):
    """多来源归并至唯一正本：同字段冲突时取优先序最高来源。

    sources: [{"source_id": str, "record": dict}, ...]
    priority: [source_id, ...] 靠前者优先
    """
    rank = {sid: i for i, sid in enumerate(priority)}
    canonical, trace = {}, []
    for item in sorted(sources, key=lambda x: rank.get(x["source_id"], len(rank))):
        for field, value in item["record"].items():
            if field not in canonical:  # 先到先得 = 优先序最高者
                canonical[field] = value
                trace.append({"field": field, "source_id": item["source_id"]})
    return {"canonical": canonical, "trace": trace}
