Parse the Apache-style access log at `/app/access.log` and create a JSON
summary at `/app/report.json`.

Success criteria:

1. Count `total_requests` as the number of non-empty log entries.
2. Count `unique_ips` as the number of distinct client IP addresses, using the
   first whitespace-delimited field on each log line.
3. Determine `top_path` by counting request targets inside the quoted HTTP
   request (for example, the path between `GET` and `HTTP/1.1`) and selecting
   the path with the highest request count.
4. Write `/app/report.json` as a valid JSON object containing the keys
   `total_requests`, `unique_ips`, and `top_path`. The two counts must be
   integers, and `top_path` must be a string.
5. Do not include any extra keys or nested structures in `/app/report.json`.
