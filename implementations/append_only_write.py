"""yuanji.append-only-write v1.0.0 参考实现：只增不覆盖。"""
import hashlib, json

def append_only_write(store, key, payload):
    """只增不覆盖：新版本追加，旧版本原样保留。"""
    entry = {
        "seq": len(store.get(key, [])),
        "content": payload,
        "hash": hashlib.sha256(
            json.dumps(payload, sort_keys=True, ensure_ascii=False).encode()
        ).hexdigest(),
    }
    store.setdefault(key, []).append(entry)  # 只追加，不修改
    return entry

def verify_append_only(store_before, store_after, key):
    """不变式：写入后，旧版本必须与写入前逐字节一致。"""
    old = store_before.get(key, [])
    return store_after[key][:len(old)] == old
