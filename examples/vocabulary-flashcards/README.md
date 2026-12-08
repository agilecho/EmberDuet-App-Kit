# 单词闪卡

打开后先看到单词。确认 `SHOW MEANING` 翻到背面，原单词保留在标题里，下方显示释义。再确认 `SHOW WORD` 翻回正面。选中 `NEXT CARD` 后确认，下一张总是从正面开始。末张的 `FIRST CARD` 返回第一张。

| 电脑宿主档案 | 切换焦点 | 确认 |
| --- | --- | --- |
| Passport | `UP` / `DOWN` | `OK_SHORT` |
| R42 | `BOOT_SHORT` / `BOOT_LONG` | `KEY_SHORT` |

换卡后焦点仍在换卡按钮上，要翻面时先切回 `SHOW MEANING`。示例词表包含 `TRACE`、`MEND` 和 `GLIDE`，释义为本项目编写的短英文，符合当前产品 Lua v1 的字形和字节限制。打开应用从第一张开始。中文版和跨次保存按 [应用计划](../../docs/示例应用开发计划.md#2-单词闪卡) 里的宿主依赖推进。

## 电脑预演

从仓库根目录运行，把 `--profile` 改成 `r42` 可重放同样的逻辑操作。

```sh
python3 -B tools/preview.py --profile passport \
  --source examples/vocabulary-flashcards/main.lua \
  --event 0:activate --event 100:next --event 200:activate
```

预演依次显示 `TRACE`、`FOLLOW A TRAIL`、换卡按钮上的焦点和下一张 `MEND`。需要交互窗口时用 `--window`，省去重放参数。

运行下面的回归检查，会分别用两个档案声明的实体键事件重放。它核对三张卡的释义、反面换卡后显示正面、翻回正面、末张回环、焦点、实际 Lua 摘要以及输出的 PNG 尺寸。`--frames` 可保留两组图，`--lua-archive` 可复用已下载的 Lua 源码归档。

```sh
python3 -B examples/vocabulary-flashcards/verify.py
```

开发和预演所用接口见 [开发指南](../../docs/开发指南.md)。
