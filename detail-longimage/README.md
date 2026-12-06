# 小鹿人系列详情长图（成品与工作脚本）

## deliverables/
电商详情长图成品，7 张 3:4 竖版切片（750×1000）+ 1 张无缝拼接长图：

- `01_首页_一只小鹿.png` — 双鹿并排 + 双场景，首页大标题
- `02_卖点_三步拼装.png` — 三步拼装分镜
- `03_正面_FRONT.png` / `04_背面_BACK.png` / `05_侧面_SIDE.png` — 多视角
- `06_尺寸图.png` — 高 23mm × 宽 10mm × 深 7mm 标注
- `07_产品信息.png` — 产品信息档案卡
- `小鹿人系列详情长图.png` — 7 切片纵向无缝拼接的整图

## scripts/
本项目装配与定向返修所用的本地脚本（Python 3 + Pillow + numpy）：

- `assemble.py` / `assemble_v2.py` / `assemble_v3.py` — 切片缩放、边缘羽化、接缝交叉淡化拼接
- `edit_v3_05.py` / `edit_v3_06*.py` / `postprocess_06.py` — 鹿头贴片替换、场景圆角、擦除参照物与旧标注、尺寸标注返修
- `build_*.ps1` / `run_v2_rest.ps1` / `regen_02.ps1` / `edit_lite.ps1` — 即梦生图节点构建与重跑流程脚本

> 通用可复用的装配/返修流程已沉淀在仓库根目录 Skill（`SKILL.md`、`references/`、`scripts/`），本目录保留的是本项目的具体实现版本。
