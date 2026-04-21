#!/bin/bash
# bisect_test.sh
# This script is run by git bisect on every commit. It returns 0 if good, 1 if bad.

# 1. Rebuild the simulator for this specific historical commit
make clean > /dev/null 2>&1
make simulator > /dev/null 2>&1
if [ $? -ne 0 ]; then
    # If the build is broken on this commit, skip it (exit code 125 tells bisect to skip)
    exit 125
fi

# 2. Run the simulator
./build/npu_sim --workload tests/resnet50.onnx --output bisect_telemetry.json > /dev/null 2>&1

# 3. Run the telemetry parser
python3 scripts/parse_telemetry.py --current bisect_telemetry.json --baseline baseline/stable_metrics.json > /dev/null 2>&1

# 4. Exit with the parser's return code (0 = Good, 1 = Bad)
exit $?
