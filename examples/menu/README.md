# 菜单与结算动画示例

[下载 menu-animations.zip · 15.69 MiB](https://raw.githubusercontent.com/RainyNight-3/cs2-thirdperson-animation/main/examples/menu/menu-animations.zip) · [61 骨角色骨架](skeleton.json) · [片段索引](clips.json) · [基础游戏依赖](stock.json)

这套示例包含根据游戏参考动作重定向到自定义角色的菜单动画。角色骨架与[对局 AimCS 示例](../aimcs)不同，请保留各自的图、骨架和虚拟路径。

## 查看内容

| 动作用途 | 片段数 |
| --- | ---: |
| 主菜单走入、待机与角色展示 | 158 |
| 回合结束的胜负演出 | 94 |
| 购买菜单 | 46 |
| MVP 横幅 | 27 |
| 队伍登场 | 12 |
| 选队 | 6 |
| 搭档模式登场 | 4 |
| 共用与叠加动作 | 5 |
| **合计** | **352** |

[片段索引](clips.json)列出了菜单入口、动画图和每个片段的路径、帧数、时长（秒）及副轨骨架。可搜索 `buy_menu`、`team_select` 或 `end_round` 定位动作。205 个片段带副轨。[骨架索引](skeleton.json)中的父索引 -1 表示根骨，局部参考变换依次为三维平移、统一缩放和四元数 `x, y, z, w`。

主菜单走入和待机、购买、选队、队伍及搭档模式登场共用 T 分支。精简后的图省去了这六个分支不会选中的 179 个 CT 片段，保留了结算用的 50 个和主菜单展示用的 3 个 CT 片段。若要恢复分阵营播放，需同时恢复相应的图引用和片段。

## 握持与道具

示例调整了 216 个片段中的手臂、手指或道具挂点，保留原动作时长和事件。主菜单还提供 8 个 MP9 专用片段。可从以下动作检查握持和松手时机。

- `t_main_menu_mp9_walkup` 从单手携行过渡到双手持枪。可对照 `t_main_menu_mp9_idle` 和 `t_main_menu_mp9_lookatgun` 检查前握把与手掌的位置。
- `t_main_menu_rifle02_lookatgun` 展示 AK-47 的双手握持。观察左手与护木的相对位置。
- `t_main_menu_molotov_toss01` 实际用于闪光弹和诱饵弹的抛接。查看图中的道具分支，避免仅凭文件名选择网格。
- `t_sel_generic_xm1014` 在选队展示时隐藏四枚备用霰弹。

已完成离线预览、编译资源回读和依赖核验。游戏中的动作混合及不同武器外观下的接触仍需实机确认。

## 读取与核验

解压后从 `animation/manuka_a15/graphs/ui/uimodel.vnmgraph_c` 读取菜单主图。压缩包包含 352 个片段、25 张图和 1 份角色骨架，共 378 个 Source 2 编译文件，17,857,900 字节，约 17.03 MiB。运行时需要基础游戏提供的 [44 份武器骨架](stock.json)。包内不含角色网格、贴图、游戏自带依赖或可编辑源工程。

从仓库根目录使用 Python 3.9 或更高版本解压到空目录并统计引用。

```sh
python -m zipfile -e examples/menu/menu-animations.zip work/menu
python cs2-thirdperson-animation/scripts/animation_size.py --root animation/manuka_a15/graphs/ui/uimodel.vnmgraph_c --layer work/menu --external examples/menu/stock.json
```

预期 `combined.files` 为 378，`combined.bytes` 为 17857900，`external` 为 44。可加 `--details` 查看逐文件摘要。

ZIP 的 SHA-256 为 `9cd280bbdd09fa759ed7c245423a5ee9d0a939a04e60f5dabd5eb9620c8f21b7`。
