# AimCS 对局动画示例

[下载 animations.zip · 17.56 MiB](https://raw.githubusercontent.com/RainyNight-3/cs2-thirdperson-animation/main/examples/aimcs/animations.zip) · [角色骨架](skeleton.json) · [武器与动作索引](weapons.json) · [基础游戏依赖](stock.json)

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

解压后共 984 个文件，20,440,649 字节，约 19.49 MiB。[stock.json](stock.json) 只列出需要从基础游戏读取的 64 份武器骨架和 25 份粒子资源。菜单使用独立骨架，因此未收录。包内也没有角色网格、贴图、可编辑源工程或游戏安装器。

## 复核下载和依赖

在仓库根目录使用 Python 3.9 或更高版本运行以下命令。请用空目录解压，避免其他资源干扰统计。

```sh
python -m zipfile -e examples/aimcs/animations.zip work/aimcs
python cs2-thirdperson-animation/scripts/animation_size.py --root animation/arsenal/world.vnmgraph_c --layer work/aimcs --external examples/aimcs/stock.json
```

预期 `combined.files` 为 984，`combined.bytes` 为 20440649，`external` 为 89。可加 `--details` 查看逐文件摘要。统计方法见[动画体积与动作数据核验](../../cs2-thirdperson-animation/references/animation-size.md)。

ZIP 的 SHA-256 为 `eee544b4b86e56400838bf461e6cdb691e883bab0b013da374de9b6ff601022e`。

## 观察肩背联动

可以从 MP9 的连射、停火和 AWP 的换弹开始。开火和停火的肩部响应写在原有的 112 个片段中。22 把武器的 60 个换弹片段补入了躯干和锁骨转动。检查时以骨盆为基准比较上半身，再以武器为基准检查双腕。俯仰角仍由 AimCS 实时处理。

换弹已离线检查 318 组输入，涵盖站蹲、极限俯仰、转向、跑动、直梯和逐发装填。解压后按主图重新核对了引用及每个文件的摘要。实际游戏中的混合效果仍需结合目标角色确认。
