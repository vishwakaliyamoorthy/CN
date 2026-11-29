# Link State Routing Algorithm using Dijkstra's algorithm
INF = 999
n = int(input("Enter number of routers: "))
print("Enter the cost matrix (999 for no direct link):")
cost = []
for _ in range(n):
    row = list(map(int, input().split()))
    if len(row) != n:
        raise ValueError("Each cost-matrix row must contain n values.")
    cost.append(row)
source = int(input(f"Enter source router (0 to {n - 1}): "))
if not 0 <= source < n:
    raise ValueError("Invalid source router.")

dist = [INF] * n
visited = [False] * n
parent = [-1] * n
dist[source] = 0
for _ in range(n):
    u = -1
    for i in range(n):
        if not visited[i] and (u == -1 or dist[i] < dist[u]):
            u = i
    if u == -1 or dist[u] == INF:
        break
    visited[u] = True
    for v in range(n):
        if not visited[v] and cost[u][v] != INF:
            new_cost = dist[u] + cost[u][v]
            if new_cost < dist[v]:
                dist[v] = new_cost
                parent[v] = u

print(f"\nLink State Routing Table for Router {source}")
print("Destination\tCost\tShortest Path")
for destination in range(n):
    if dist[destination] == INF:
        print(f"{destination}\t\tINF\tNo path")
        continue
    path = []
    current = destination
    while current != -1:
        path.append(current)
        current = parent[current]
    path.reverse()
    path_string = " -> ".join(map(str, path))
    print(f"{destination}\t\t{dist[destination]}\t{path_string}")
