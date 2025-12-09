def FCFS(n,arrvial_time,brust_time):
    process = []

    for i in range(n):
        process.append((f"P{i+1}", arrvial_time[i], brust_time[i]))

    process.sort(key=lambda x :x[1])

    start_time = [0] * n
    TAT_time = [0] * n 
    WT_time = [0] * n
    completion_time = [0] * n 

    for i in range(n):
        pid,at,bt = process[i] 
        start_time[i] = max(completion_time[i-1]if i>0 else 0 ,at)
        completion_time[i] = start_time[i] + bt 
        TAT_time[i] = completion_time[i] - at
        WT_time[i] = TAT_time[i] - bt
        


    avg_TAT = sum(TAT_time)/n
    avg_WT = sum(WT_time)/n

    print("PID\tAT\tBT\tST\tCT\tTAT\tWT")
    for i in range(n):
        print(f"{process[i][0]}\t{process[i][1]}\t{process[i][2]}\t{start_time[i]}\t{completion_time[i]}\t{TAT_time[i]}\t{WT_time[i]}")
    print(f"\nAverage TAT = {avg_TAT}")

    print(f"Average WT = {avg_WT}")





#main 

n = int(input("input total number of process"))
 
arrival = []
brust = []

print("\ninput arrival time and brust time, here: ")

for i in range(n):
    at,bt = map(int,input(f"p{i+1} (arrival,brust): ").split()) 
    arrival.append(at)
    brust.append(bt)


FCFS(n,arrival,brust)



