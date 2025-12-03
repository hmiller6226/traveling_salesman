import numpy as np

# Function to read the distance matrix from a file
def read_distance_matrix(file_path):
    with open(file_path, 'r') as file:
        num_cities = int(file.readline())  # Read the number of cities
        distances = np.loadtxt(file, dtype=float)  # Read the matrix
    return num_cities, distances

# Function to calculate the cost of the current tour...

# Rest of the code remains the same...

# Read the distance matrix from the file
file_path = '50_60.0_5.0.out'  # Update with the correct file path
num_cities, distances_matrix = read_distance_matrix(file_path)

# Function to calculate the cost of the current tour
def calculate_tour_cost(tour, distances):
    total_cost = float(0.0)
    for i in range(len(tour) - 1):
        total_cost += distances[tour[i]][tour[i + 1]]
    total_cost += distances[tour[-1]][tour[0]] # Return to the starting city
    #print(total_cost)
    return total_cost

# Function to find the nearest unvisited neighbor
def find_nearest_neighbor(city, visited, distances):
    nearest_city = None
    min_distance = float('inf')
    for next_city in range(len(distances)):
        if next_city != city and not visited[next_city] and distances[city][next_city] < min_distance:
            nearest_city = next_city
            min_distance = distances[city][next_city]
    return nearest_city

# Nearest Neighbor Heuristic to generate an initial tour
def nearest_neighbor_heuristic(distances):
    n = len(distances)
    start_city = 0  # Starting city
    visited = [False] * n
    tour = [start_city]
    visited[start_city] = True

    while len(tour) < n:
        nearest_city = find_nearest_neighbor(tour[-1], visited, distances)
        tour.append(nearest_city)
        visited[nearest_city] = True

    return tour

# Branch and Bound DFS Algorithm
def branch_and_bound_dfs(distances):
    n = len(distances)
    initial_tour = nearest_neighbor_heuristic(distances)
    stack = [(initial_tour, 0)]  # Stack to store states (tour, current cost)

    best_cost = float('inf')
    best_tour = None

    while stack:
        current_tour, current_cost = stack.pop()

        if len(current_tour) == n:  # Fully visited all cities
            current_cost += distances[current_tour[-1]][current_tour[0]]  # Return to the starting city
            if current_cost < best_cost:
                best_cost = current_cost
                best_tour = current_tour

        else:
            last_city = current_tour[-1]
            for next_city in range(n):
                if next_city not in current_tour:
                    new_tour = current_tour + [next_city]
                    new_cost = current_cost + distances[last_city][next_city]
                    if new_cost < best_cost:
                        stack.append((new_tour, new_cost))

    return best_tour, best_cost

# Solve the TSP using Branch and Bound algorithm
best_tour, best_cost = branch_and_bound_dfs(distances_matrix)
print("Best tour:", best_tour)
print("Best cost:", best_cost)