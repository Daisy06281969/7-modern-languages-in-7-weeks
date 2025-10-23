import psutil

#The goal of this program is to teach me about decision automation

cpu_usage = psutil.cpu_percent(interval=1)
mem_usage = psutil.virual_memory()

if cpu_usage > 85 and mem_usage > 85:
    print("Warning: High resource usage")
    print(f"CPU USAGE: {cpu_usage}% /n MEM USAGE: {mem_usage}%")
else:
    print("All systems normal")
    print(f"CPU USAGE: {cpu_usage}% /n MEM USAGE: {mem_usage}%")
    