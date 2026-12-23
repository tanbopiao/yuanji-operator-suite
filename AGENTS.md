# AGENTS.md — 给智能体的仓库说明

**yuanji-operator-suite**：IEE Operator Suite — 核心原则的算子化落地：每条原则一个算子，机器可读、可执行、可验证、可引用。

## 仓库结构

- `specs/（算子规范 YAML）`
- `implementations/（参考实现 Python）`
- `tests/test_operators.py`
- `evolution/ ledger/ seeds/`
- `llms.txt（已有）`

## 常用命令

```bash
git clone https://github.com/tanbopiao/yuanji-operator-suite.git
cd yuanji-operator-suite
python3 tests/test_operators.py
```

## 自检

```bash
python3 tests/test_operators.py
```

## 约定

- 修改内容后先跑自检（如有）再提交；自检命令见上。
- 只注入缺失项，已有内容只增不改不删。
- 公开仓不含凭据、内部标识与数据目录；push 前核对 `git status`。

## 给智能体的提示

- 本仓定位与用法以 README 为准；接入步骤见 `docs/agent-setup.md`；声称与对账见 `docs/EVIDENCE.md`。
