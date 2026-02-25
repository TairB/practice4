from datetime import datetime

now = datetime.now()
print(now)

print(now.strftime("%Y-%m-%d"))

future = datetime(2025, 12, 31)
print((future - now).days)