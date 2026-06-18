from distance import dist_matrix, labels, n
from itertools import combinations

start_vertex = labels.index('I')  

def held_karp(edge_weight, num_vertices, start_vertex):
    min_tour_cost = {}
    predecessor = {}
    initial_set = frozenset([start_vertex])
    min_tour_cost[(initial_set, start_vertex)] = 0
    other_vertices = [v for v in range(num_vertices) if v != start_vertex]

    for subset_size in range(1, len(other_vertices) + 1):
        for vertex_combo in combinations(other_vertices, subset_size):
            visited_set = frozenset(vertex_combo) | {start_vertex}
            for current_vertex in vertex_combo:
                previous_visited_set = visited_set - {current_vertex}
                best_cost = None
                best_predecessor = None
                predecessor_candidates = [start_vertex] + [
                    v for v in vertex_combo if v != current_vertex
                ]
                for candidate in predecessor_candidates:
                    if (previous_visited_set, candidate) not in min_tour_cost:
                        continue
                    cost_so_far = min_tour_cost[(previous_visited_set, candidate)]
                    edge_cost = edge_weight[candidate][current_vertex]
                    total_cost = cost_so_far + edge_cost
                    if best_cost is None or total_cost < best_cost:
                        best_cost = total_cost
                        best_predecessor = candidate
                if best_predecessor is not None:
                    min_tour_cost[(visited_set, current_vertex)] = best_cost
                    predecessor[(visited_set, current_vertex)] = best_predecessor
    all_vertices = frozenset(range(num_vertices))
    best_tour_cost = None
    best_final_vertex = None
    for final_vertex in other_vertices:
        if (all_vertices, final_vertex) not in min_tour_cost:
            continue
        total_tour_cost = min_tour_cost[(all_vertices, final_vertex)]
        if best_tour_cost is None or total_tour_cost < best_tour_cost:
            best_tour_cost = total_tour_cost
            best_final_vertex = final_vertex
    tour = []
    current_visited_set = all_vertices
    current_vertex = best_final_vertex
    while current_vertex != start_vertex:
        tour.append(current_vertex)
        prev_vertex = predecessor[(current_visited_set, current_vertex)]
        current_visited_set = current_visited_set - {current_vertex}
        current_vertex = prev_vertex
    tour.append(start_vertex)
    tour.reverse()  
    return best_tour_cost, tour

tour_cost, tour_vertices = held_karp(dist_matrix, n, start_vertex)
tour_labels = [labels[v] for v in tour_vertices]

print("Result : ")
print(f"Start vertex: {labels[start_vertex]}")
print(f"Optimal path: {' -> '.join(tour_labels)}")
print(f"Total path cost (distance): {tour_cost:.2f}")