# 悬赏 3 当前进展报告：环境就绪与数据缺口

- 源码：`https://github.com/DeepRoboticsLab/lightning-lm-deep-robotics`
- 固定 SHA：`9eb9f9381ca5aea8d3d0008a3ca94e6265c9ecbf`（2026-10-22）
- 环境：Ubuntu 22.04.5，ROS 2 Humble，PCL 1.12.1，OpenCV 4.5.4
- 状态：**原版已编译通过、可执行文件齐全；M20 LibraryF bag 未获取，尚未产生建图结果**

## 1. 编译与可执行文件

- `scripts/install_dep.sh` rc=0；`scripts/build.sh` rc=0，`-j4` 总耗时约 259 s，仅有警告。
- `ros2 pkg executables lightning` 输出 6 个可执行文件：
  `publish_map`、`run_loc_offline`、`run_loc_online`、`run_rviz`、`run_slam_offline`、`run_slam_online`。
- `run_slam_offline --help` 可正常打印 usage。
- 为无窗口环境准备了 `m20_pro_headless.yaml`，与官方 `m20_pro.yaml` 的唯一差异是 `system.with_ui: false`。

## 2. 数据缺口

官方 `doc/validation.md` 只给出本机路径与参考记录，没有公开下载入口。已核查：

| 入口 | 结果 |
|---|---|
| 仓库 README / doc | 只有本机路径 `/home/ubuntu/deep-robotics/dataset/m20_lidar_data/libraryf/libraryf_0.db3` |
| GitHub 组织/Release | 无数据集仓库或 release |
| 开发者资源站、离线文档 | 未找到数据集页面 |
| 社区搜索 | 只有悬赏帖；另一位参与者也在原帖询问数据位置 |
| 帖子中提到的网盘 | 只有 Lite3 的 building1/2/3、road2 等，无 M20 LibraryF |

数据规格（来自官方文档）：

| 项目 | 值 |
|---|---|
| 格式 | ROS 2 rosbag2 SQLite `.db3` |
| 话题 | `/LIDAR/POINTS`（sensor_msgs/PointCloud2）、`/IMU`（sensor_msgs/Imu） |
| 预设 | `config/m20_pro.yaml` |
| 时长 | 1109.77 s |
| LiDAR / IMU 消息数 | 11098 / 213167 |
| 离线建图点数 | 1,762,406 |
| 匹配 accepted/attempted | 5222 / 5222 |

## 3. 数据到位后的执行计划

1. 记录 bag SHA256、字节数、`ros2 bag info` 输出；
2. 官方配置（仅关 UI）跑基线，全新地图目录，保存完整日志、耗时、峰值内存；
3. 按 `docs/FIX_PLAN.md` 运行候选修复（首推 `loop_closing.with_height: true` + 回环约束强度调整），逐项对比；
4. 同视角/同尺度输出主图书馆俯视图与回环区域剖面图；
5. 输出墙线夹角/残差、对角线差、z 分位数等量化指标；
6. 在未参与调参的新数据上复测，验证泛化性；
7. 仅当基线与优化版都能在同一份数据上复现对比时，才提交领奖申请。

## 4. 证据文件

| 文件 | 内容 |
|---|---|
| `evidence/git_sha.txt` | 源码完整 SHA |
| `evidence/executables.txt` | 可执行文件清单 |
| `evidence/m20_pro_headless.yaml` / `config_diff.txt` | headless 配置及唯一差异 |
| `evidence/logs/bag_check.log` | 缺 bag 时的检查输出（rc=2） |
| `evidence/logs/build.log` | 原版编译日志 |
| `scripts/run_libraryf.sh` | bag 到位后的运行入口 |
| `scripts/plot_map.py` | 俯视/剖面绘图 |
