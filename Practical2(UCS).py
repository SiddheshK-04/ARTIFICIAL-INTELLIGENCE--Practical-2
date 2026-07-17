//Given a weighted graph representing cities and distances between them, write a Python program to find the least-cost path from Arad to Bucharest using Uniform Cost Search (UCS). [Provide any other weighted graph for applying UCS]
import heapq
graph = {
    'Mumbai': [('Pune', 150), ('Hyderabad', 700)],
    'Pune': [('Mumbai', 150), ('Bangalore', 840)],
    'Hyderabad': [('Mumbai', 700), ('Chennai', 630)],
    'Bangalore': [('Pune', 840), ('Chennai', 350)],
    'Chennai': []
}
def ucs(start, goal):
    pq = []
    heapq.heappush(pq, (0, start, []))  # (cost, current city, path)
    visited = set()
    while pq:
        cost, city, path = heapq.heappop(pq)


        if city in visited:
            continue
        path = path + [city]
        visited.add(city)
        if city == goal:
            return cost, path
        for neighbor, distance in graph[city]:
            if neighbor not in visited:
                heapq.heappush(pq, (cost + distance, neighbor, path))
    return float("inf"), []


start = "Mumbai"
goal = "Chennai"


cost, path = ucs(start, goal)


print("Least Cost:", cost)
print("Path:", " -> ".join(path))
print("Siddhesh Kamble (T009)")
