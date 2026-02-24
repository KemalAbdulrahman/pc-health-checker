print("== PC Health Check ==")

cpu = 45
memory = 60
disk = 70

print(f"CPU: {cpu}% | Memory: {memory}% | Disk: {disk}%")

if cpu > 80 or memory > 80 or disk > 80:
	print("High usage detected!")
else:
	print("All systems normal")

