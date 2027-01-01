# CS2 第三人称动画工作流

把 CS2 第三人称武器动作适配到不同体型、手型和骨架的自定义角色。工作流覆盖初始映射、逐枪微调、骨骼与蒙皮对照、动作衔接和实机复查。

所有武器共用一份中文 Skill。仓库还提供武器记录模板，以及生成复查清单和统计动画体积的 Python 工具。角色、游戏资源、动画编辑器与编译工具需要自行准备。请使用你有权使用的素材。

## 从哪里开始

| 需求 | 入口 |
| --- | --- |
| 查看角色骨架、武器分支和已编译的对局动画 | [AimCS 示例与下载](https://github.com/RainyNight-3/cs2-thirdperson-animation/tree/main/examples/aimcs) |
| 查看主菜单、购买、选队、登场与结算动画 | [菜单示例与下载](https://github.com/RainyNight-3/cs2-thirdperson-animation/tree/main/examples/menu) |
| 新角色、换骨架、其他武器或装备 | [第三人称动画主流程](cs2-thirdperson-animation/SKILL.md) |
| 实时 AimCS、独立武器骨链、极限下瞄时肘腕异常 | [实时求解与轨迹](cs2-thirdperson-animation/references/aimcs.md) |
| 双手切刀、翻转、抛接和道具跟随 | [刀具与道具](cs2-thirdperson-animation/references/equipment.md) |
| 对局与菜单分别占多少、是否增加烘焙 | [动画体积与动作数据核验](cs2-thirdperson-animation/references/animation-size.md) |
| AK-47 的食指回扣、弧形弹匣、拉机柄 | [AK-47 专项](cs2-thirdperson-animation/references/ak47.md) |
| M4A1-S 握持、拍击、拆装消音器，或与 M4A4 对照 | [M4 系列专项](cs2-thirdperson-animation/references/m4-family.md) |
| 沙鹰拔枪、双手包握和停火衔接 | [手枪与双持 · 沙漠之鹰](cs2-thirdperson-animation/references/pistol-family.md#沙漠之鹰沙鹰) |
| 狙击枪、其他步枪、冲锋枪、霰弹枪和机枪 | [长枪分类](cs2-thirdperson-animation/references/long-guns.md) |

## 查看示例

两个示例使用不同的角色骨架，按用途分别下载。索引和参考姿势可以直接在仓库中查看。使用 Skill 无需下载动画包。

| 示例 | 角色骨架 | 动作索引 | 下载 |
| --- | --- | --- | --- |
| [对局 AimCS](https://github.com/RainyNight-3/cs2-thirdperson-animation/tree/main/examples/aimcs) | [79 骨](https://github.com/RainyNight-3/cs2-thirdperson-animation/blob/main/examples/aimcs/skeleton.json) | [65 个武器与装备分支](https://github.com/RainyNight-3/cs2-thirdperson-animation/blob/main/examples/aimcs/weapons.json) | [对局 ZIP · 915 个片段](https://raw.githubusercontent.com/RainyNight-3/cs2-thirdperson-animation/main/examples/aimcs/animations.zip) |
| [菜单与结算](https://github.com/RainyNight-3/cs2-thirdperson-animation/tree/main/examples/menu) | [61 骨](https://github.com/RainyNight-3/cs2-thirdperson-animation/blob/main/examples/menu/skeleton.json) | [片段、帧数、时长与副轨](https://github.com/RainyNight-3/cs2-thirdperson-animation/blob/main/examples/menu/clips.json) | [菜单 ZIP · 352 个片段](https://raw.githubusercontent.com/RainyNight-3/cs2-thirdperson-animation/main/examples/menu/menu-animations.zip) |

## 给模型使用

下载或克隆仓库，只需把 `cs2-thirdperson-animation` 整个目录放到工具读取 Skill 的位置，保留内部目录结构。使用时调用 `$cs2-thirdperson-animation` 并写明武器和动作。以前单独安装过沙鹰或 M4A1-S 快捷入口的用户，更新主目录后可移除旧入口。

如果工具不支持 Skill，可以直接让模型读取主流程，再按任务读取相关专题。下面的示例说明了目标角色、武器、要保留的姿势和允许执行的范围。

> 用第三人称动画工作流适配一个窄肩、小手的角色。M4A1-S 在蹲姿上瞄换弹末尾会突然抬枪，平视正常。请保留平视握姿，检查操作手回护木、手腕 IK 接管和回瞄的先后顺序。给我看正侧面骨架对照和手部慢放，先别编译。

## 怎么复查

1. [从绑定姿态建立初映](cs2-thirdperson-animation/references/mapping-and-baseline.md)，确认实际骨骼链、关节轴和可见武器挂点。
2. 对照源动作、初映和候选。先看完整动作，再用固定机位检查[双手与活动件](cs2-thirdperson-animation/references/grip-and-motion.md)以及[切换和换弹时序](cs2-thirdperson-animation/references/reload-and-timing.md)。
3. 分开记录离线观察、编译回读和实机结果。预览正常但实机异常时，检查[运行图和挂点](cs2-thirdperson-animation/references/carry-and-runtime.md)，再按[交付流程](cs2-thirdperson-animation/references/validation-and-delivery.md)核对实际加载的资源。

### 可选检查表

工具只依赖 Python 3.9 或更高版本的标准库。把[空模板](cs2-thirdperson-animation/assets/weapon-profile.json)复制到仓库外的工作目录，命名为 `profile.json`。填写 `target_rig` 和 `weapon_id`，按实际动作修改 `scope`。默认包含站蹲、平视与上下瞄、持枪与切入、换弹和射击共 24 个组合。

从仓库根目录运行以下命令。示例使用与仓库同级的 `work` 目录。

```sh
python cs2-thirdperson-animation/scripts/review.py plan ../work/profile.json ../work/review.json
python cs2-thirdperson-animation/scripts/review.py check ../work/profile.json ../work/review.json --stage offline
```

新表所有项都待测，检查时返回 1 属于正常结果。按[逐段视频与覆盖检查](cs2-thirdperson-animation/references/weapon-animation-review.md)填写观察记录和证据路径，再分别检查 `offline`、`native` 和 `game`。工具能发现漏项和证据文件缺失。动作是否自然、有没有穿模，需要回看实际画面。

## License

This project's workflow documentation, templates, and code are licensed under the [GNU Affero General Public License, version 3 only](LICENSE) (`AGPL-3.0-only`).
