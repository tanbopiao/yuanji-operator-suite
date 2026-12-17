"""yuanji.same-source-verify v1.0.0 参考实现：同源校验。"""
import hashlib

def fingerprint(content: str) -> str:
    return hashlib.sha256(content.encode("utf-8")).hexdigest()

def same_source_verify(content: str, baseline_fingerprint: str) -> dict:
    """同源校验：算指纹、比基准，返回判定与本次指纹。"""
    fp = fingerprint(content)
    return {"is_same_source": fp == baseline_fingerprint, "fingerprint": fp}
