n = int(input("Enter number of processes: "))

bt = []
wt = [0] * n
tat = [0] * n

for i in range(n):
    bt.append(int(input(f"Enter burst time of P{i+1}: ")))

for i in range(1, n):
    wt[i] = wt[i-1] + bt[i-1]

for i in range(n):
    tat[i] = wt[i] + bt[i]

print("\nProcess\tBT\tWT\tTAT")

for i in range(n):
    print(f"P{i+1}\t{bt[i]}\t{wt[i]}\t{tat[i]}")

print("Average Waiting Time:", sum(wt)/n)
print("Average Turnaround Time:", sum(tat)/n)