"""yuanji.steady-state-check v1.0.0 参考实现：稳态运行检查。"""

def steady_state_check(checks):
    """稳态判定：全部检查项通过为稳态，异常如实列出。"""
    failed = [c["name"] for c in checks if not c.get("ok", False)]
    return {"is_steady": not failed, "failed": failed}
