import json
import argparse
import sys

def load_json(filepath):
    with open(filepath, 'r') as f:
        return json.load(f)

def check_regressions(current, baseline, threshold_pct=5.0):
    """
    Compares current metrics against baseline. 
    Fails if execution latency increases, or throughput decreases by more than threshold.
    """
    regressions_found = False
    
    # Extract key metrics
    cur_latency = current['execution_latency_cycles']
    base_latency = baseline['execution_latency_cycles']
    
    cur_throughput = current['throughput_ops_per_cycle']
    base_throughput = baseline['throughput_ops_per_cycle']
    
    cur_cache_misses = current['l2_cache_misses']
    base_cache_misses = baseline['l2_cache_misses']

    print("=== NPU Telemetry Evaluation ===")
    
    # 1. Latency Check (Lower is better)
    latency_diff = ((cur_latency - base_latency) / base_latency) * 100
    print(f"Latency: {cur_latency} cycles (Baseline: {base_latency}) -> {latency_diff:+.2f}%")
    if latency_diff > threshold_pct:
        print(f"Latency regression detected (> {threshold_pct}% threshold)")
        regressions_found = True

    # 2. Throughput Check (Higher is better)
    throughput_diff = ((cur_throughput - base_throughput) / base_throughput) * 100
    print(f"Throughput: {cur_throughput} ops/cycle (Baseline: {base_throughput}) -> {throughput_diff:+.2f}%")
    if throughput_diff < -threshold_pct:
        print(f"Throughput regression detected (> {threshold_pct}% drop)")
        regressions_found = True

    # 3. Cache Misses (Lower is better)
    cache_diff = ((cur_cache_misses - base_cache_misses) / base_cache_misses) * 100
    print(f"L2 Cache Misses: {cur_cache_misses} (Baseline: {base_cache_misses}) -> {cache_diff:+.2f}%")
    if cache_diff > threshold_pct:
        print(f"Cache miss rate spike detected (> {threshold_pct}% threshold)")
        regressions_found = True

    return regressions_found

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Parse NPU Telemetry and detect regressions.")
    parser.add_argument("--current", required=True, help="Path to current run telemetry JSON")
    parser.add_argument("--baseline", required=True, help="Path to baseline telemetry JSON")
    args = parser.parse_args()

    current_data = load_json(args.current)
    baseline_data = load_json(args.baseline)

    has_regression = check_regressions(current_data, baseline_data)

    if has_regression:
        sys.exit(1) # Signal failure to CI/CD pipeline
    else:
        print("No performance regressions detected.")
        sys.exit(0)
