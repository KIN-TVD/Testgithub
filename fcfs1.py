def fcfs(n,arrvail_time,brust_time):
    process = []

    for i in range(n):
        process.append((f"P{i+1}", arrvail_time[i] , brust_time[i]))

    process.sort(key=lambda x : (x[1],x[2]))


    start_time = [0] * n
    CT_time = [0] * n 
    TAT_time = [0] * n
    WT_time = [0] * n


    for i in range(n):
        pid,at,bt = process[i]
        start_time[i] = max(CT_time[i-1] if i>0 else 0, at)
        CT_time[i] = start_time[i] + bt 
        TAT_time[i] = CT_time[i] - at
        WT_time[i] = TAT_time[i] - bt

    avg_TAT = sum(TAT_time)/n
    avg_WT = sum(WT_time)/n

    print(f"PID\tArrvial\tBrust\tStart_time\tCT_time\tTAT_time\tWT_time")
    for i in range(n):
        print(f"{process[i][0]}\t{process[i][1]}\t{process[i][2]}\t{start_time[i]}\t{CT_time[i]}\t{TAT_time[i]}\t{WT_time[i]}")
    print(avg_TAT)
    print(avg_WT)

    
        

#main 

n = int(input("so tien trinh cua process: "))

arrvial = []
brust = []

print("Nhap arrvail and brust: ")
for i in range(n):
    at,bt = map(int,input(f"P{i+1} (arrvial,brust):").split())
    arrvial.append(at)
    brust.append(bt)

fcfs(n,arrvial,brust)
