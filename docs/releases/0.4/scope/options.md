# Forge 0.4 Scope Options

## Option A: Usable Hermes Runtime Session

把 0.3 handoff generalize 为正式 `forge run` / `status` / `attach` / `stop`，写出 RuntimeSession metadata 和 launch prompt。

- 优点：直接解决用户反馈的使用摩擦。
- 风险：仍不是 production bridge，需要明确边界。
- 结论：0.4 当前采用。

## Option B: Production Hermes Bridge

让 Forge 直接控制 Hermes session store、读取真实 transcript、写回 RunRecord。

- 优点：更接近完整产品闭环。
- 风险：范围过大，需要 provider/session API、错误恢复、隐私和 audit 设计。
- 结论：推迟。

## Option C: OpenClaw Adapter Prototype

实现 OpenClaw projection 或 Runtime Instance handoff。

- 优点：验证 runtime-agnostic。
- 风险：不解决当前 Hermes 使用体验。
- 结论：推迟。

## Option D: Web/TUI

为 Forge Runtime Session 做交互界面。

- 优点：长期体验更好。
- 风险：当前 control-plane/Runtime boundary 尚未完全稳定。
- 结论：推迟。
