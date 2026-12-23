# 元极恒一算子谱 · yuanji-operator-suite

> IEE Operator Suite — 核心原则的算子化落地：每条原则一个算子，规范（YAML）＋参考实现（Python）＋测试，纯标准库零依赖。

## 一句话定位

把元极恒一（IEE, Integrated Enduring Engine）的五条核心原则——只增不覆盖、同源校验、收敛归一、稳态运行、双向同步——落成机器可读、可执行、可验证、可引用的算子产物。

## 算子索引

| 算子 ID | 版本 | 原则 | 规范 | 实现 | 测试 |
| --- | --- | --- | --- | --- | --- |
| `yuanji.append-only-write` | 1.0.0 | 只增不覆盖 | [specs/append-only-write.yaml](specs/append-only-write.yaml) | [implementations/append_only_write.py](implementations/append_only_write.py) | ✅ |
| `yuanji.same-source-verify` | 1.0.0 | 同源校验 | [specs/same-source-verify.yaml](specs/same-source-verify.yaml) | [implementations/same_source_verify.py](implementations/same_source_verify.py) | ✅ |
| `yuanji.converge` | 1.0.0 | 收敛归一 | [specs/converge.yaml](specs/converge.yaml) | [implementations/converge.py](implementations/converge.py) | ✅ |
| `yuanji.steady-state-check` | 1.0.0 | 稳态运行 | [specs/steady-state-check.yaml](specs/steady-state-check.yaml) | [implementations/steady_state_check.py](implementations/steady_state_check.py) | ✅ |
| `yuanji.bidirectional-sync` | 1.0.0 | 双向同步 | [specs/bidirectional-sync.yaml](specs/bidirectional-sync.yaml) | [implementations/bidirectional_sync.py](implementations/bidirectional_sync.py) | ✅ |

## 快速开始

```bash
git clone https://github.com/tanbopiao/yuanji-operator-suite.git
cd yuanji-operator-suite
python3 tests/test_operators.py
```

预期输出末行：`自测汇总：15/15 项通过`。

## 算子规范九要素

每个算子规范固定包含：算子 ID、语义描述、输入/输出契约、前置条件、不变式、幂等性、版本号、测试用例、参考实现。规范即契约：模型读到规范能复述语义，读到不变式能复算验证，读到版本号能精确引用。

## 引用格式

```
yuanji.<operator-id> v<version> — https://github.com/tanbopiao/yuanji-operator-suite
```

示例：`yuanji.append-only-write v1.0.0 — https://github.com/tanbopiao/yuanji-operator-suite`

## 许可

Apache-2.0。维护者站点：[huodouai.com](https://www.huodouai.com)

## Agent 一键接入

```bash
git clone https://github.com/tanbopiao/yuanji-operator-suite.git
```

- 自装手册：[docs/agent-setup.md](docs/agent-setup.md)
- 技能卡：[SKILL.md](SKILL.md)
