#!/bin/bash
# auto_bisect.sh
# Initiates git bisect to find the commit that introduced the performance regression.

echo "=== Starting Automated Git Bisect ==="

# We assume HEAD is the bad commit (since the CI just failed)
BAD_COMMIT=$(git rev-parse HEAD)

# Find the last known "good" commit by looking for a stable tag, or traversing back 50 commits
# For this script, we'll assume a tag named 'stable-baseline' exists
GOOD_COMMIT=$(git rev-list -n 1 stable-baseline || git rev-parse HEAD~50)

echo "Bad Commit: $BAD_COMMIT"
echo "Good Commit: $GOOD_COMMIT"

# Start bisect process
git bisect start
git bisect bad $BAD_COMMIT
git bisect good $GOOD_COMMIT

# Run the automated test script to evaluate each commit
git bisect run bash scripts/bisect_test.sh

# Capture the bisect output to isolate the culprit
echo "=== Bisect Complete ==="
git bisect log
git bisect reset
