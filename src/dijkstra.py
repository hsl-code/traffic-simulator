from collections import defaultdict
import logging
  

def dijkstra(journey_time, nodes_list, source_index=0):
    """Dijkstra's single source cheapest path algorithm.""" 

    row = journey_time.shape[0] 
    col = journey_time.shape[1] 

    min_journey_time = [float("Inf")] * row 
    parent = [-1] * row 
    min_journey_time[source_index] = 0
    
    # Add all vertices in queue 
    queue = [] 
    for i in range(row): 
        queue.append(i) 
            
    # Find shortest path for all vertices 
    while queue: 
        u = next_min_node(min_journey_time, queue)       
        queue.remove(u) 

        for i in range(col): 
            if journey_time[u, i] and i in queue: 
                if min_journey_time[u] + journey_time[u, i] < min_journey_time[i]: 
                    min_journey_time[i] = min_journey_time[u] + journey_time[u, i] 
                    parent[i] = u 

    optimal_paths = get_optimal_paths(min_journey_time, parent, source_index, journey_time, nodes_list)

    return optimal_paths, min_journey_time

 
def next_min_node(min_journey_time,queue):
    minimum = float("Inf") 
    min_index = -1

    for i in range(len(min_journey_time)): 
        if min_journey_time[i] < minimum and i in queue: 
            minimum = min_journey_time[i] 
            min_index = i 
    return min_index


def find_path(parent, j, path):
    if parent[j] == -1 :  
        path.append(j) 
        return
    find_path(parent, parent[j], path) 
    path.append(j)
    return path


def get_optimal_paths(min_journey_time, parent, source_index, journey_time, nodes_list):
    optimal_paths = [[] for i in range(len(min_journey_time))]

    logging.debug("Source-Destination Pair \t\tDistance from Source \tPath") 
    for i in range(len(min_journey_time)):  
        path = find_path(parent, i, [])
        logging.debug("{} --> {} \t\t{} \t{}".format(nodes_list[source_index], nodes_list[i], min_journey_time[i], path)),

        if path is not None:
            optimal_paths[i] = [((path[p], path[p + 1]), journey_time[path[p], path[p + 1]]) for p in range(len(path) - 1)]

            log_optimal_path(optimal_paths, nodes_list, i, min_journey_time)

    return optimal_paths


def log_optimal_path(optimal_paths, nodes_list, i, min_journey_time):
    if nodes_list[i] in ['e', 'f']:
        log_string = ""

        for index, segment in enumerate(optimal_paths[i]):
            edge, journey_time = segment
            if index > 0:
                log_string += "--> {}".format((nodes_list[edge[0]], nodes_list[edge[1]]))
            else:
                log_string += "Optimal Path: {}".format((nodes_list[edge[0]], nodes_list[edge[1]]))

        logging.info(log_string)
        logging.info("Minimum journey time = {} minutes".format(min_journey_time[i]))