
n = int(input("Enter number of processes: "))

bt = []
rt = []
wt = [0] * n
tat = [0] * n

for i in range(n):
    bt.append(int(input(f"Enter burst time of P{i+1}: ")))

q = int(input("Enter time quantum: "))
rt = bt.copy()

time = 0

while True:
    done = True

    for i in range(n):
        if rt[i] > 0:
            done = False

            if rt[i] > q:
                time += q
                rt[i] -= q
            else:
                time += rt[i]
                wt[i] = time - bt[i]
                rt[i] = 0

    if done:
        break

for i in range(n):
    tat[i] = wt[i] + bt[i]

print("\nProcess\tBT\tWT\tTAT")

for i in range(n):
    print(f"P{i+1}\t{bt[i]}\t{wt[i]}\t{tat[i]}")

print("Average Waiting Time:", sum(wt)/n)
print("Average Turnaround Time:", sum(tat)/n)
