
events = [
    "LOGIN_SUCCESS",
    "LOGIN_FAILED",
    "LOGIN_FAILED",
    "LOGIN_SUCCESS",
    "LOGIN_FAILED",
    "LOGIN_SUCCESS",
    "LOGIN_FAILED"
]

stats = {
    "LOGIN_SUCCESS": 0,
    "LOGIN_FAILED": 0
}

for event in events:
    if event in stats:
        stats[event] += 1

print("=== CYBERLOG ANALYZER ===")
print()

print("Successful logins:", stats["LOGIN_SUCCESS"])
print("Failed logins:", stats["LOGIN_FAILED"])

print()

if stats["LOGIN_FAILED"] >= 3:
    print("WARNING: Suspicious activity detected!")
else:
    print("System status: Normal")
