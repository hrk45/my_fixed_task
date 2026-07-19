Use the access log at /app/access.log. Parse it and write a JSON report to /app/report.json.
1. Create /app/report.json at the absolute path /app/report.json.
2. The file must contain a JSON object with exactly these keys: total_requests, unique_ips, and top_path.
3. The values must be total_requests = 6, unique_ips = 3, and top_path = "/index.html".
