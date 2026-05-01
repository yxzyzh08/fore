# Track 03 Notes

用户明确不喜欢 `iterations` 作为目录名。产品发布后每个新版本的文档集合应使用 `docs/releases/<version>/`，例如 `docs/releases/0.1/`、`docs/releases/0.2/`、`docs/releases/0.3/`。

0.1 的 `design-contract.md` 是 requirements baseline review 后的执行入口；后续 review gate 拆分为 canonical validation review、Hermes projection review 和 release-gate sweep review，而不是在版本内新增 `reviews/` 目录。
