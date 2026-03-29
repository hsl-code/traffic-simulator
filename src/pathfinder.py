# pathfinder
import numpy as np
import logging
import random

from network_data import NetworkData
from dijkstra import dijkstra


def pathfinder(network_data, vehicles_list, timestep, demand):
    """Find optimal paths for every vehicle in a given traffic network."""
    all_journey_times = {'e': [],
                         'f': []}  # path as a string, journey_time in minutes
    all_journeys = [[] for i in range(demand)]
    time_lapse = 0  # time passed between vehicles entering the network
    num_timesteps = 0
    source_index = network_data.node_index['s']
    logging.debug("Source index = {}".format(source_index))

    for vehicle_index in range(demand):
        logging.info("Start shortest path calculation for vehicle {}".format(vehicle_index))
        time_lapse += timestep
        num_timesteps += 1
        logging.debug("Timelapse (minutes): {}".format(time_lapse))
        logging.debug("No. of timesteps passed: {}".format(num_timesteps))

        dest = choose_destination()  # set destination
        logging.debug("Destination: {}".format(dest))
        dest_index = network_data.node_index[dest]

        logging.info("Get current link counts and journey times...")
        network_data.update(num_timesteps)  # get current link counts and journey times

        logging.info("Find path of least time...")
        optimal_paths, min_journey_times = dijkstra(network_data.journey_time, 
                                                    network_data.nodes_list, 
                                                    source_index=source_index)  # find path of least time

        all_journey_times[dest].append(min_journey_times[dest_index])
        all_journeys[vehicle_index] = (dest, sum([j for e, j in optimal_paths[dest_index]]), 
                                      [(network_data.nodes_list[e[0]], network_data.nodes_list[e[1]])
                                       for e, j in optimal_paths[dest_index]])

        logging.info("Write new link counts to network data...")
        network_data.write(optimal_paths[dest_index])

    return all_journeys


def choose_destination():
    """Weighted coin to decide which destination to go to.
    
    Ref. 35% of trips are s to e, 65% to f
    """
    dice_roll = random.uniform(0, 1)

    if dice_roll < 0.65:
        return 'f'
    else:
        return 'e'
