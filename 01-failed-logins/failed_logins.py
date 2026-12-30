log_lines = [
"Failed password for root from 10.0.0.5",
"Accept password for eddy from 10.0.0.8",
"Failed password for admin from 10.0.0.5",
"Failed password for root from 10.0.0.9",
"Failed password for admin from 10.0.0.10",
]

failed = {}

for line in log_lines:
	if "Failed password" in line:
		ip=line.split()[-1]
		failed[ip]=failed.get(ip,0)+1
for ip, count in failed.items():
	print(ip, "failed", count, "times")
