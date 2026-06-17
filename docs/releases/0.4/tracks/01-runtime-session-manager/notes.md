# Track 01 Notes

0.4 draft 的 `forge run` 默认仍用 0.3 `software-rd` projection 和 Runtime Instance handoff，不重新定义 production bridge。

`--skip-validation` 只用于测试和开发；默认路径会先执行 canonical asset validation、Hermes projection validation 和 Runtime Instance handoff validation。
