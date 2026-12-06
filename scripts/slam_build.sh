#!/bin/bash
# 悬赏3：编译 Lightning-LM（Pangolin + lightning）
set -o pipefail
ROOT="$HOME/work/deep_s10_bounty"
RUN=20261205_233800
D="$ROOT/evidence/03_slam/$RUN"
source /opt/ros/humble/setup.bash
cd "$ROOT/repos/lightning-lm-deep-robotics" || exit 1
start=$(date +%s)
CMAKE_BUILD_PARALLEL_LEVEL=4 bash scripts/build.sh > "$D/logs/build.log" 2>&1
rc=$?
end=$(date +%s)
echo "build_rc=$rc elapsed_s=$((end-start))"
tail -20 "$D/logs/build.log"
exit $rc
