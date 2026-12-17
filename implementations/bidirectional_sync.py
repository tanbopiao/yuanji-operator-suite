"""yuanji.bidirectional-sync v1.0.0 参考实现：双向同步。"""

def bidirectional_sync(local, remote):
    """双向同步：按 updated_at 新者胜合并，变更留痕。

    local/remote: {key: {"value": any, "updated_at": int}}
    """
    merged, changes = {}, []
    keys = set(local) | set(remote)
    for k in keys:
        l, r = local.get(k), remote.get(k)
        if l and (not r or l["updated_at"] >= r["updated_at"]):
            merged[k] = l
            if not r or l["updated_at"] > r["updated_at"]:
                changes.append({"key": k, "direction": "local->remote"})
        else:
            merged[k] = r
            if l or r:
                changes.append({"key": k, "direction": "remote->local"})
    return {"merged": merged, "changes": changes}
