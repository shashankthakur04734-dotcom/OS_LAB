
n = int(input("Enter number of processes: "))

bt = []
pr = []
wt = [0] * n
tat = [0] * n

for i in range(n):
    bt.append(int(input(f"Enter burst time of P{i+1}: ")))
    pr.append(int(input(f"Enter priority of P{i+1}: ")))

process = sorted(range(n), key=lambda i: pr[i])

for i in range(1, n):
    wt[process[i]] = wt[process[i-1]] + bt[process[i-1]]

for i in range(n):
    tat[i] = wt[i] + bt[i]

print("\nProcess\tBT\tPriority\tWT\tTAT")

for i in process:
    print(f"P{i+1}\t{bt[i]}\t{pr[i]}\t\t{wt[i]}\t{tat[i]}")

print("Average Waiting Time:", sum(wt)/n)
print("Average Turnaround Time:", sum(tat)/n)
