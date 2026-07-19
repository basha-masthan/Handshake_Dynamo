There is an Apache-style access log at /app/access.log in the working directory.
Analyze the traffic and produce a JSON summary report.

Write your report to /app/report.json with exactly these fields:

1. `total_requests` — total number of log lines (non-empty lines).
2. `unique_ips` — number of distinct client IP addresses.
3. `top_path` — the request path (e.g. `/index.html`) with the highest count.
   Break ties by choosing the path that appears first in the log.

Success criteria:

1. The file /app/report.json exists and is valid JSON.
2. `total_requests` is the correct count of non-empty lines in the log.
3. `unique_ips` is the correct count of distinct IP addresses.
4. `top_path` is the request path with the most occurrences.
