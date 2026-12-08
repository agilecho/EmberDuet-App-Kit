---
name: emberduet-app-preview
description: Build the real EmberDuet PC Lua host and preview App Kit scripts. Use for local setup, Passport or R42 profiles, deterministic input replay, and captured UI frames.
---

# 电脑预演 EmberDuet 应用

从 App Kit 根目录运行 `python3 -B tools/preview.py --help`。跟随 [开发指南](../../../docs/开发指南.md) 指定实际 EmberDuet 源码及 `--profile passport` 或 `--profile r42`。需要离线运行时传入 `--lua-archive`，预演器仍校验归档和源码。

- 传入当前应用的 `--source`。默认路径用于试跑模板。以 `--event 0:activate` 等非递减时间的逻辑动作重放，按需把结果导出到新的 `--frames` 目录。
- 从帧中检查 `source_sha256`、`focus`、`view` 和 `progress`。至少核对首帧、动作完成后的状态，以及应用要求的关键失败行为。一个退出码只能证明工具调用结果。
- 使用板型、需要的接口和实际预演输出说明覆盖范围。声学效果、实体键、断电恢复和真机内存以各自实测为准。
