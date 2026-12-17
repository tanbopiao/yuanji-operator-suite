"""元极恒一算子谱：五算子不变式最小测试集。"""
import json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "implementations"))

from append_only_write import append_only_write, verify_append_only
from same_source_verify import fingerprint, same_source_verify
from converge import converge
from steady_state_check import steady_state_check
from bidirectional_sync import bidirectional_sync

results = []

def check(name, cond):
    results.append((name, bool(cond)))

# 1. 只增不覆盖
store_before = {}
append_only_write(store_before, "k", {"v": 1})
snapshot = json.dumps(store_before, sort_keys=True)
store_after = json.loads(snapshot)
append_only_write(store_after, "k", {"v": 2})
old_read = store_after["k"][0]
check("append-only: 旧版本原样读出", old_read["content"] == {"v": 1} and old_read["seq"] == 0)
check("append-only: 旧版本逐字节一致", verify_append_only(json.loads(snapshot), store_after, "k"))
check("append-only: 序号严格递增", store_after["k"][1]["seq"] == 1)

# 2. 同源校验
fp = fingerprint("正本内容")
r1 = same_source_verify("正本内容", fp)
r2 = same_source_verify("正本内容", fp)
r3 = same_source_verify("正本内容X", fp)
check("same-source: 同内容判定同源", r1["is_same_source"] is True)
check("same-source: 重复校验结果一致", r1 == r2)
check("same-source: 改一字即不同源", r3["is_same_source"] is False)

# 3. 收敛归一
src = [{"source_id": "b", "record": {"x": 2, "y": 20}},
       {"source_id": "a", "record": {"x": 1}}]
r = converge(src, ["a", "b"])
check("converge: 冲突取优先序最高", r["canonical"]["x"] == 1)
check("converge: 非冲突字段保留", r["canonical"]["y"] == 20)
check("converge: 来源可追溯", all("source_id" in t for t in r["trace"]))
r_again = converge(src, ["a", "b"])
check("converge: 重复归并幂等", r == r_again)

# 4. 稳态检查
ok = steady_state_check([{"name": "a", "ok": True}, {"name": "b", "ok": True}])
bad = steady_state_check([{"name": "a", "ok": True}, {"name": "b", "ok": False}])
check("steady: 全过为稳态", ok == {"is_steady": True, "failed": []})
check("steady: 一败即非稳态且如实列出", bad == {"is_steady": False, "failed": ["b"]})

# 5. 双向同步
local = {"k1": {"value": "L", "updated_at": 2}}
remote = {"k2": {"value": "R", "updated_at": 3}}
m = bidirectional_sync(local, remote)
check("sync: 两端新键互见", m["merged"]["k1"]["value"] == "L" and m["merged"]["k2"]["value"] == "R")
check("sync: 变更留痕方向", {c["direction"] for c in m["changes"]} == {"local->remote", "remote->local"})
m2 = bidirectional_sync(m["merged"], m["merged"])
check("sync: 重复同步无新变更", m2["changes"] == [])

passed = sum(1 for _, ok in results if ok)
for name, ok in results:
    print(("PASS" if ok else "FAIL"), name)
print(f"自测汇总：{passed}/{len(results)} 项通过")
sys.exit(0 if passed == len(results) else 1)
