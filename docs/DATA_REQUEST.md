# 数据申请（可直接回复到悬赏 3 原帖）

您好，我也是参与【开源悬赏3｜修正 LibraryF 建图畸变与回环点云分层】的开发者。目前已经完成原版 Lightning-LM 的编译与离线建图环境准备（固定源码 `9eb9f93`，Ubuntu 22.04 + ROS 2 Humble，`run_slam_offline` 可用），但按帖子给出的线索未能获取 M20 LibraryF 的原始 bag：

- 目标仓库 `README.md` / `doc/validation.md` 只给出本机路径 `/home/ubuntu/deep-robotics/dataset/m20_lidar_data/libraryf/libraryf_0.db3`，没有下载地址；
- 开发者资源站、离线文档与社区搜索未找到数据集入口；
- 帖子中提到的网盘里只有 Lite3 的 building1/2/3、road2 等数据，没有 M20 LibraryF。

能否请您提供 M20 LibraryF 数据的下载方式（网盘/直链/申请流程），或确认该数据是否由官方单独发放？我已准备好 `run_libraryf.sh` 与俯视/剖面绘图脚本，拿到 `libraryf_0.db3` 后会按同一份数据提交基线版本与优化版本的对比材料（主图书馆俯视轮廓、回环区域同一位置侧视/剖面、z 分布统计），并附上源码 SHA、配置差异与完整日志。

谢谢！
