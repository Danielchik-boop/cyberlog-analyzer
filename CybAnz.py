print("=== CYBERLOG ANALYZER ===")
print()

print("Successful logins:", stats["LOGIN_SUCCESS"])
print("Failed logins:", stats["LOGIN_FAILED"])

print()

if stats["LOGIN_FAILED"] >= 3:
    print("WARNING: Suspicious activity detected!")
else:
    print("System status: Normal")
