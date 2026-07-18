# Log Report

You are given an Apache-style access log at `/app/access.log`. Parse it and produce a JSON summary report at `/app/report.json`.

## Success criteria

1. The file `/app/report.json` exists and is valid JSON.
2. The JSON contains a `total_requests` key with integer value equal to the number of non-empty log lines.
3. The JSON contains a `unique_ips` key with integer value equal to the count of distinct source IPs.
4. The JSON contains a `top_path` key with string value equal to the most-requested path.
