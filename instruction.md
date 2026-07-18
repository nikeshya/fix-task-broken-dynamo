# Log Report

You are given an Apache-style access log at `/app/access.log`. Parse it and produce a JSON summary report at `/app/report.json`.

The report **must** be a JSON object with exactly these keys:

1. `total_requests` — the total number of log lines (requests) in the file.
2. `unique_ips` — the number of distinct client IP addresses.
3. `top_path` — the request path that appears most frequently.

## Success criteria

- `/app/report.json` exists and is valid JSON.
- `total_requests` is an integer equal to the number of non-empty log lines.
- `unique_ips` is an integer equal to the count of distinct source IPs.
- `top_path` is a string equal to the most-requested path.
