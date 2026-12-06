#!/bin/bash
# 悬赏3：安装 lightning-lm 依赖
set -o pipefail
ROOT="$HOME/work/deep_s10_bounty"
RUN=20261205_233800
D="$ROOT/evidence/03_slam/$RUN"
mkdir -p "$D/scripts" "$D/figures" "$D/logs"
source /opt/ros/humble/setup.bash
cd "$ROOT/repos/lightning-lm-deep-robotics" || exit 1
git rev-parse HEAD > "$D/git_sha.txt"
git log -1 --format='%H%n%cI%n%s' >> "$D/git_sha.txt"
bash scripts/install_dep.sh > "$D/logs/install_dep.log" 2>&1
rc=$?
echo "install_rc=$rc"
tail -15 "$D/logs/install_dep.log"
exit $rc
