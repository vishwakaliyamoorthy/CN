# Distance Vector Routing Algorithm
INF = 999
n = int(input("Enter number of routers: "))
print("Enter the cost matrix (999 for no direct link):")
cost = []
for i in range(n):
    row = list(map(int, input().split()))
    if len(row) != n:
        raise ValueError("Each cost-matrix row must contain n values.")
    cost.append(row)

dist = [row[:] for row in cost]
next_hop = [[-1] * n for _ in range(n)]
for i in range(n):
    for j in range(n):
        if i != j and cost[i][j] != INF:
            next_hop[i][j] = j

for _ in range(n - 1):
    changed = False
    for i in range(n):
        for neighbor in range(n):
            if i == neighbor or cost[i][neighbor] == INF:
                continue
            for destination in range(n):
                if dist[neighbor][destination] == INF:
                    continue
                new_cost = cost[i][neighbor] + dist[neighbor][destination]
                if new_cost < dist[i][destination]:
                    dist[i][destination] = new_cost
                    next_hop[i][destination] = neighbor
                    changed = True
    if not changed:
        break

for i in range(n):
    print(f"\nRouting table for Router {i}")
    print("Destination\tCost\tNext Hop")
    for j in range(n):
        if i == j:
            print(f"{j}\t\t0\t-")
        elif dist[i][j] == INF:
            print(f"{j}\t\tINF\t-")
        else:
            print(f"{j}\t\t{dist[i][j]}\t{next_hop[i][j]}")
