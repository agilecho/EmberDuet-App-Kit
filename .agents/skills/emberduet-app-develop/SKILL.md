---
name: emberduet-app-develop
description: Develop or adapt a Lua application for EmberDuet App Kit. Use for a new device app, a planned example, or changes to app interactions, local content, and supported device actions.
---

# 开发 EmberDuet Lua 应用

定位 App Kit 目录及用户选择的 EmberDuet 源码。先读 [开发指南](../../../docs/开发指南.md) 和 [目标固件规格](../../../docs/固件规格与部署预检.md)。任务属于首批八款之一时，同时读 [对应应用计划](../../../docs/示例应用开发计划.md)。

1. 写清用户打开应用后能完成的一条操作链，列出要用的显示、数据、时间或设备能力。运行目标的 `preview.py describe --profile <name>`，并用实际宿主或板卡档案核对接口。缺口写成前置依赖。
2. 从 [Lua 模板](../../../templates/lua-app/main.lua) 起步。用 `app.ui` 组织状态与两个逻辑动作。把 `app.state_put` 用作宿主管理的同次启动检查点。界面和内容按目标公开能力实现。
3. 用 [emberduet-app-preview](../emberduet-app-preview/SKILL.md) 验证实际帧和动作，并按 [预检结果表](../../../docs/固件规格与部署预检.md#部署前预检) 给出原因和改法。遇到故障查 [emberduet-app-debug](../emberduet-app-debug/SKILL.md)。包含具名设备验证且已获授权时走 [emberduet-app-device-test](../emberduet-app-device-test/SKILL.md)。
4. 交付 Lua 源码及必要的使用说明和内容出处。列出实际跑过的板型、关键操作、失败反馈、源码摘要，以及设备和发布状态。

设备 Skill 的参数、权限和回执以所选 EmberDuet 的详细设计及目标声明为准。需要新能力时，在应用计划中登记依赖，把设备操作交给原生服务。现有应用或固件用来理解功能，示例用原创实现和可分发内容。
