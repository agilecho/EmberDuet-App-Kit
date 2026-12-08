---
name: emberduet-app-debug
description: Diagnose EmberDuet Lua app startup, rejected UI text, input routing, checkpoint, memory, or instruction failures using host and device evidence.
---

# 排查 EmberDuet Lua 应用

记录失败的源码、板型档案、最小操作序列和第一条诊断。先在 [电脑预演](../emberduet-app-preview/SKILL.md) 中重放可复现的部分。宿主错误输出包含 `code`，脚本错误通常还能给出 `source`、`line` 和 `phase`。

- 文字被拒时，对照 [产品 Lua v1](../../../docs/开发指南.md#当前产品-lua-v1) 的字形和单字段字节数。中文字库存在于设备系统界面中，应用是否能使用它取决于宿主的接口声明。
- 动作无效时，逐帧核对焦点与 `primary`、`secondary` 的路由，并区分逻辑动作与系统保留手势。
- 恢复异常或超额时，核对同次启动的检查点格式、状态更新时机、VM 配额和单回调指令限制。修正根因后重放相同操作并检查状态。
- 只有设备上发生的问题，按具名设备、固件和日志窗口取证。交回可复现的操作及证据摘要。
