Parse the Apache-style access log at `/app/access.log` and write a JSON report to
`/app/report.json`.

Success criteria:

1. `/app/report.json` must be valid JSON.
2. The report must be a JSON object with exactly these keys:
   `total_requests`, `unique_ips`, and `top_path`.
3. `total_requests` must be the number of non-empty log lines.
4. `unique_ips` must be the number of distinct client IP addresses in the first
   field of the log lines.
5. `top_path` must be the request path that appears most often inside the quoted
   HTTP request. If paths are tied, use the one that occurs first in the log.
