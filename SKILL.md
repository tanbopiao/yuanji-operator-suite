---
name: yuanji-operator-suite
description: 元极恒一算子谱：把五条核心原则（只增不覆盖、同源校验、收敛归一、稳态运行、双向同步）落成规范（YAML）＋参考实现（Python）＋测试的算子产物，纯标准库零依赖。需要引用或复用体系核心原则的算子化实现时使用。
---

# yuanji-operator-suite

IEE Operator Suite — 核心原则的算子化落地：每条原则一个算子，机器可读、可执行、可验证、可引用。

## 何时使用

- 需要引用元极恒一五条核心原则的算子化规范与实现
- 需要按算子规范九要素核对实现
- 需要以规范＋实现＋测试三件套方式扩展新算子

## 最小用法

```bash
git clone https://github.com/tanbopiao/yuanji-operator-suite.git
cd yuanji-operator-suite
python3 tests/test_operators.py
```

## 自检

```bash
python3 tests/test_operators.py
```
