#!/bin/bash
# 悬赏3：验证可执行文件、准备 headless 配置、检查 bag
set -o pipefail
ROOT="$HOME/work/deep_s10_bounty"
REPO="$ROOT/repos/lightning-lm-deep-robotics"
RUN=20261205_233800
D="$ROOT/evidence/03_slam/$RUN"
mkdir -p "$D/scripts" "$D/figures" "$D/logs"
cp /mnt/d/山猫机器人/_agent/run_libraryf.sh "$D/scripts/"
cp /mnt/d/山猫机器人/_agent/plot_map.py "$D/scripts/"
chmod +x "$D/scripts/run_libraryf.sh"
source /opt/ros/humble/setup.bash
cd "$REPO"
source scripts/setup.bash
echo "=== executables ==="
ros2 pkg executables lightning | tee "$D/executables.txt"
echo "=== config diff (headless) ==="
cp config/m20_pro.yaml "$D/m20_pro_headless.yaml"
sed -i 's/^  with_ui: true/  with_ui: false/' "$D/m20_pro_headless.yaml"
diff -u config/m20_pro.yaml "$D/m20_pro_headless.yaml" > "$D/config_diff.txt" || true
cat "$D/config_diff.txt"
echo "=== bag check ==="
bash "$D/scripts/run_libraryf.sh" "$RUN" > "$D/logs/bag_check.log" 2>&1
echo "bag_check_rc=$?"
cat "$D/logs/bag_check.log"
echo "=== app help ==="
timeout 20 ros2 run lightning run_slam_offline --help > "$D/logs/help_run_slam_offline.log" 2>&1
echo "help_rc=$?"
head -20 "$D/logs/help_run_slam_offline.log"
