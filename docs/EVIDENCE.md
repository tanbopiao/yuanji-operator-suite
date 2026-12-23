# EVIDENCE · 声称即对账

## 声称即对账表

| 产品声称 | 证据类型 | 如何复现 | 预期结果 |
| --- | --- | --- | --- |
| 五条核心原则各有规范（YAML）＋参考实现（Python）＋测试 | 结构审读＋自测 | 对照算子索引表逐条查看 specs/implementations，跑 python3 tests/test_operators.py | 索引、规范、实现、测试一一对应 |
| 纯标准库零依赖 | 环境实测 | 干净环境跑测试 | 无第三方依赖安装 |

> 定性声称以文档审读与结构核对为准；可跑命令以本机重跑为准。

## 一键复现

```bash
git clone https://github.com/tanbopiao/yuanji-operator-suite.git
python3 tests/test_operators.py
```

## 回链

维护者站点与成果总册：[huodouai.com](https://huodouai.com)
