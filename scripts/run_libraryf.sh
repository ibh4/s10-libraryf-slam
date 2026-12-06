#!/bin/bash
# 悬赏3 离线建图入口：先检查 bag，再跑原版 Lightning-LM
set -euo pipefail
ROOT="$HOME/work/deep_s10_bounty"
REPO="$ROOT/repos/lightning-lm-deep-robotics"
RUN="${1:-20261205_233800}"
D="$ROOT/evidence/03_slam/$RUN"
BAG="${BAG:-$ROOT/data/m20_lidar_data/libraryf/libraryf_0.db3}"
MAP="${MAP:-$ROOT/data/maps/libraryf_$RUN}"
CONFIG="${CONFIG:-$D/m20_pro_headless.yaml}"

mkdir -p "$D/logs"
if [ ! -f "$CONFIG" ]; then
  cp "$REPO/config/m20_pro.yaml" "$CONFIG"
  sed -i 's/^  with_ui: true/  with_ui: false/' "$CONFIG"
fi
if [ ! -f "$BAG" ]; then
  echo "MISSING_BAG=$BAG"
  echo "请将官方 M20 LibraryF 的 libraryf_0.db3 放到该绝对路径（或设置 BAG 环境变量）。"
  exit 2
fi
mkdir -p "$MAP"
if [ -n "$(ls -A "$MAP" 2>/dev/null)" ]; then
  echo "MAP_DIR_NOT_EMPTY=$MAP"
  exit 3
fi

source /opt/ros/humble/setup.bash
source "$REPO/scripts/setup.bash"
cd "$REPO"
echo "sha=$(git rev-parse HEAD)"
echo "bag=$BAG"
echo "config=$CONFIG"
echo "map=$MAP"
/usr/bin/time -v ros2 run lightning run_slam_offline \
  --config "$CONFIG" --input_bag "$BAG" --map_path "$MAP" \
  > "$D/logs/run.log" 2>&1
rc=$?
echo "run_rc=$rc"
echo "--- last 20 lines ---"
tail -20 "$D/logs/run.log"
exit $rc
