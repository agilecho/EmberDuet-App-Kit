# EmberDuet App Kit

EmberDuet 的开源应用开发套件。用开发者 Skill 和 Lua 模板启动一个应用，在电脑上验证画面和按键，再交给兼容的 EmberDuet 设备。首批八款应用同时是面向用户的发布计划和开发者可读的示例。 [现有示例](examples/README.md) · [八款应用开发计划](docs/示例应用开发计划.md)

## 试跑第一个应用

准备 macOS 或 Linux、Python 3.9+、C11 编译器，以及与本目录并列的 `EmberDuet` 源码目录。根目录运行下面的命令，预演器会从 Lua 官方下载并校验固定的 5.4.9 源包，再调用 EmberDuet 的真实 Lua 宿主。

```sh
python3 -B tools/preview.py --profile passport \
  --event 0:activate --event 100:next --event 200:activate
```

计数从 `0` 变为 `1`，切换焦点后，确认会把它清零。输出为逐帧 JSON。使用 `--profile r42` 预演 R42，使用 `--frames` 导出 PNG。如果 EmberDuet 在别处，传入 `--emberduet-root`。如果已下载源码归档，传入 `--lua-archive` 可离线试跑。 [开发指南](docs/开发指南.md) · [Lua 官方源包](https://www.lua.org/ftp/)

选目标设备时，先查板型的屏幕、按键和 Lua 限额。准备发到设备时，再核对实际构建、应用包兼容性和授权。 [固件规格与部署预检](docs/固件规格与部署预检.md)

## 用 AI 开发

在本项目根目录打开支持项目 Skill 的编码工具，调用 `$emberduet-app-develop`。其他工具也可直接读取同一份 Skill 文件。

> 用 $emberduet-app-develop 基于 Lua 模板开发一个点击计数器，标题用 STUDY COUNTER。先在 Passport 和 R42 预演，核对计数、切换焦点和清零。

[开发者 Skill](.agents/skills/emberduet-app-develop/SKILL.md) · [Skill 索引](docs/开发指南.md#skills) · [Lua 模板](templates/lua-app/main.lua)

开发流程借鉴 AI Passport 的主 Skill 与专项 Skill 分工。实际运行接口来自 EmberDuet。 [AI Passport 官方开发者 Skill](https://github.com/FoloToy/ai-passport/blob/c1edee11d69904eb9ff5040f368ad4980f40eeb5/skills/README.md) · [Apache-2.0 许可](LICENSE)
