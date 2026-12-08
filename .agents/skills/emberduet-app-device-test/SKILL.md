---
name: emberduet-app-device-test
description: Verify an EmberDuet Lua app on an explicitly authorized target device. Use for on-device execution, button and display checks, or verification of a supported signed installation.
---

# 在 EmberDuet 设备上验证应用

根据用户已给的授权，按 [部署预检](../../../docs/固件规格与部署预检.md#部署前预检) 核对目标板型、运行固件及构建、描述符摘要、应用身份和拟执行的操作。使用所选 EmberDuet 源码中对应的真机流程及工具说明。确认相同 Lua 源码已经完成 [电脑预演](../emberduet-app-preview/SKILL.md)。

- R42 临时运行只有具名兼容开发宿主可用。先查看 `firmware/tools/app_usb.py --help` 并按支持的流程核对 `status`、构建与描述符，再取得设备上的限时允许运行状态。
- Passport 或签名应用沿作品对应的正式安装流程核对签名域、能力、资源和激活状态。原厂固件、未知构建或缺少可核验的开发入口时，保留 PC 结果并报告缺口。
- 记录传输和运行回执中的实际对象、提交帧与版本，再按任务核验实体按键、屏幕或声音。设备改写、固件恢复和发布使用各自已获授权的动作范围。
