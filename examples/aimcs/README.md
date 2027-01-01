# AimCS 对局动画示例

[下载 animations.zip · 17.04 MiB](https://raw.githubusercontent.com/RainyNight-3/cs2-thirdperson-animation/main/examples/aimcs/animations.zip) · [角色骨架](skeleton.json) · [武器与动作索引](weapons.json) · [基础游戏依赖](stock.json)

这套示例展示一个自定义角色如何用独立武器骨链、站蹲动作和实时 AimCS 处理不同俯仰角。动作基于游戏参考重定向，并针对角色比例调整了握点、手指、肘部和动作衔接。包内是 Source 2 编译资源，适合对照骨架、查看运行图引用和复核体积。

## 从哪里看

1. 打开 [skeleton.json](skeleton.json)。每根骨骼都有索引、名称、父索引和相对父骨的参考变换。索引从 0 开始，根骨的父索引为 -1。变换依次为三维平移、统一缩放和四元数 `x, y, z, w`。
2. 找到 `wpnPivot` → `wpn` → `wpnHand_L`、`wpnHand_R`。左右握点跟随武器骨链，实际手骨位于手臂链上。`wpnAimIntent` 单独挂在根骨下。适配其他角色时重新核对骨长、轴向和握点。
3. 在 [weapons.json](weapons.json) 里搜索武器名。例如 AK-47 的 `id` 是 `ak`，对应 `animation/arsenal/state/ak.vnmgraph_c`。索引列出 65 个武器和装备分支，包含刀具与投掷物。动作名用于查找分支，多个动作可以共用片段或运行逻辑。
4. 解压后从 `animation/arsenal/world.vnmgraph_c` 进入对局图。保留原有目录和资源名，图中包含对这些路径的引用。查看动作需要能读取相应 Source 2 格式的工具，驱动运行图还需要配套参数和游戏依赖。

## 包内资源

| 编译资源 | 数量 | 内容 |
| --- | ---: | --- |
| `.vnmskel_c` | 2 | 79 骨角色骨架、10 骨 XM1014 专用副骨架 |
| `.vnmgraph_c` | 67 | 对局主图、65 个分支图和移动图 |
| `.vnmclip_c` | 915 | 对局动作片段，部分片段带武器或道具副轨 |

解压后共 984 个文件，19,839,056 字节，约 18.92 MiB。[stock.json](stock.json) 只列出需要从基础游戏读取的 64 份武器骨架和 25 份粒子资源。菜单使用独立骨架，因此未收录。包内也没有角色网格、贴图、可编辑源工程或游戏安装器。

## 复核下载和依赖

在仓库根目录使用 Python 3.9 或更高版本运行以下命令。请用空目录解压，避免其他资源干扰统计。

```sh
python -m zipfile -e examples/aimcs/animations.zip work/aimcs
python cs2-thirdperson-animation/scripts/animation_size.py --root animation/arsenal/world.vnmgraph_c --layer work/aimcs --external examples/aimcs/stock.json
```

预期 `combined.files` 为 984，`combined.bytes` 为 19839056，`external` 为 89。可加 `--details` 查看逐文件摘要。统计方法见[动画体积与动作数据核验](../../cs2-thirdperson-animation/references/animation-size.md)。

ZIP 的 SHA-256 为 `73166c18fbc39dfe5ee3c2adc2bf2a606ff5679eaa9e425ca0c8a25f7e54b311`。

发布前已将解压后的资源与分层预览逐项比对。离线回放覆盖全部 65 个分支的蹲姿极限下瞄持握和站姿平视切入，另抽查长枪下瞄换弹、双手切刀等，共 188 组输入。打包前后的姿势矩阵一致。这项检查只验证打包一致性，未覆盖所有实机状态。
