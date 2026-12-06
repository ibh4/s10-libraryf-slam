# 山猫 S10 / M20 LibraryF 建图修复（开源悬赏 3）

目标：优化 `DeepRoboticsLab/lightning-lm-deep-robotics` 的建图算法或处理流程，解决 M20 LibraryF 场景中的两处问题：

1. **主图书馆平面畸变**：实际建筑为正方形，重建轮廓需恢复正方形、消除明显平面变形；
2. **弯曲回环区域高度分层**：回环后同一区域点云在高度方向需正确对齐；
3. **泛化性**：优化后的建图需在实机未见过的数据上稳定运行，而非只对 LibraryF 特调。

- 上游基线：`9eb9f9381ca5aea8d3d0008a3ca94e6265c9ecbf`
- 环境：Ubuntu 22.04 + ROS 2 Humble + PCL 1.12 + OpenCV 4.5；原版 Lightning-LM 已编译通过，6 个可执行文件均可用
- **当前状态：等待官方 M20 LibraryF 数据（`libraryf_0.db3`）**。公开渠道未找到该 bag，本仓库不包含、也不伪造任何建图结果。

## 已准备内容

| 文件 | 作用 |
|---|---|
| `docs/DATA_REQUEST.md` | 可直接发到悬赏帖的数据申请说明 |
| `docs/FIX_PLAN.md` | 两处缺陷的候选修复方案与对比指标 |
| `docs/REPORT.md` | 环境、编译、可执行文件与数据缺口的完整记录 |
| `scripts/run_libraryf.sh` | bag 到位后一键跑原版离线建图 |
| `scripts/plot_map.py` | 从 `global.pcd` 生成俯视图/剖面图 |
| `scripts/slam_install.sh` / `slam_build.sh` / `slam_verify.sh` | 依赖安装、编译、可执行文件校验 |
| `data_requirements.txt` | bag 的格式、话题、期望路径与官方参考值 |
| `evidence/` | 源码 SHA、可执行文件清单、headless 配置差异、构建与 bag 检查日志 |

## 数据到位后的验收流程

1. 记录 bag SHA256、`ros2 bag info` 与实际话题/消息类型/时长；
2. 用官方 `m20_pro.yaml`（仅 `with_ui: false`）在新地图目录运行基线，保存 stdout/stderr、退出码、墙钟与峰值内存；
3. 运行优化版（候选配置见 `FIX_PLAN.md`），同样保存完整日志；
4. 用相同的俯视视角与尺度对比主图书馆轮廓；用同一位置的侧视/剖面对比回环区域高度；
5. 输出 `roi.json`、角点/墙线拟合残差、回环区域 z 分布（IQR/极差）；
6. 在至少一份未参与调参的新数据上重复，验证泛化性。

## 说明

- 本仓库只包含脚本、配置、报告与证据，不包含上游源码与数据集；复现脚本从官方仓库拉取固定 SHA。
- 上游 Lightning-LM 使用其仓库自带许可证；本仓库仅提供悬赏复现材料。
