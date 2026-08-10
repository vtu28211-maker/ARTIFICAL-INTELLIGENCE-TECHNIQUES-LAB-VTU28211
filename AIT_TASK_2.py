distance = {
    'A': {'A': 0,  'B': 10, 'C': 8,  'D': 9, 'E': 7},
    'B': {'A': 10, 'B': 0,  'C': 10, 'D': 5, 'E': 6},
    'C': {'A': 8,  'B': 10, 'C': 0,  'D': 8, 'E': 9},
    'D': {'A': 9,  'B': 5,  'C': 8,  'D': 0, 'E': 6},
    'E': {'A': 7,  'B': 6,  'C': 9,  'D': 6, 'E': 0}
}


def calculate_cost(tour):
    cost = 0

    for i in range(len(tour) - 1):
        cost += distance[tour[i]][tour[i + 1]]

    # Return to starting city
    cost += distance[tour[-1]][tour[0]]

    return cost


def hill_climbing():

    current = ['A', 'B', 'C', 'D', 'E']
    current_cost = calculate_cost(current)

    while True:

        best = current
        best_cost = current_cost

        # Keep A fixed and swap the other cities
        for i in range(1, len(current)):
            for j in range(i + 1, len(current)):

                neighbour = current.copy()

                neighbour[i], neighbour[j] = neighbour[j], neighbour[i]

                neighbour_cost = calculate_cost(neighbour)

                if neighbour_cost < best_cost:
                    best = neighbour
                    best_cost = neighbour_cost

        # No better neighbour found
        if best_cost >= current_cost:
            break

        current = best
        current_cost = best_cost

    return current, current_cost


tour, cost = hill_climbing()

print("Tour:", tour)
print("Cost:", cost)

