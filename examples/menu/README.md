# 菜单与结算动画示例

[下载 menu-animations.zip · 22.72 MiB](https://raw.githubusercontent.com/RainyNight-3/cs2-thirdperson-animation/main/examples/menu/menu-animations.zip) · [61 骨角色骨架](skeleton.json) · [片段索引](clips.json) · [基础游戏依赖](stock.json)

这套示例包含根据游戏参考动作重定向到自定义角色的菜单动画。角色骨架与[对局 AimCS 示例](../aimcs)不同，请保留各自的图、骨架和虚拟路径。

## 查看内容

| 动作用途 | 片段数 |
| --- | ---: |
| 主菜单走入、待机与角色展示 | 276 |
| 回合结束的胜负演出 | 94 |
| 购买菜单 | 80 |
| MVP 横幅 | 27 |
| 队伍登场 | 23 |
| 选队 | 12 |
| 搭档模式登场 | 6 |
| 共用与叠加动作 | 5 |
| **合计** | **523** |

[片段索引](clips.json)列出了菜单入口、动画图和每个片段的路径、帧数、时长（秒）及副轨骨架。可搜索 `buy_menu`、`team_select` 或 `end_round` 定位动作。370 个片段带副轨。[骨架索引](skeleton.json)中的父索引 -1 表示根骨，局部参考变换依次为三维平移、统一缩放和四元数 `x, y, z, w`。

523 是主图递归引用的片段数。包内保留 T、CT 和共用动作。按当前图的条件，主菜单走入和待机、购买、选队、队伍及搭档模式登场固定选择 T 分支。结算和部分场景展示仍引用 CT 动作。这个结论来自编译图的静态检查，未逐个在游戏内播放。

## 读取与核验

解压后从 `animation/manuka_a15/graphs/ui/uimodel.vnmgraph_c` 读取菜单主图。压缩包包含 523 个片段、25 张图和 1 份角色骨架，共 549 个 Source 2 编译文件，25,757,497 字节，约 24.56 MiB。运行时需要基础游戏提供的 [45 份武器骨架](stock.json)。包内不含角色网格、贴图、游戏自带依赖或可编辑源工程。

从仓库根目录使用 Python 3.9 或更高版本解压到空目录并统计引用。

```sh
python -m zipfile -e examples/menu/menu-animations.zip work/menu
python cs2-thirdperson-animation/scripts/animation_size.py --root animation/manuka_a15/graphs/ui/uimodel.vnmgraph_c --layer work/menu --external examples/menu/stock.json
```

预期 `combined.files` 为 549，`combined.bytes` 为 25757497，`external` 为 45。可加 `--details` 查看逐文件摘要。

ZIP 的 SHA-256 为 `12a1f5bd063a94082cdb477df5fe9644ad318ac5e0e9b0f48e6b9bfa0b006371`。
