# find optimal paths and journey times for a range of traffic demand for a given network
import numpy as np
import logging
import csv
import matplotlib.pyplot as plt
import subprocess

logging.basicConfig(filename='nash_equilibrium.log', 
                    filemode='w', 
                    format='%(name)s - %(levelname)s - %(message)s',
                    datefmt='%H:%M:%S',
                    level=logging.INFO)

from network_data import NetworkData
from pathfinder import pathfinder
from plot_journey_times import plot_linear_model_journey_times
from plot_network import plot_network


def fractional_improvement(no_tunnel_case, tunnel_case):
    return (np.array(no_tunnel_case) - np.array(tunnel_case)) / np.array(no_tunnel_case) 

def generate_vehicles(test_demand):
    """Generate vehicles at the first N timesteps."""
    length = 100000  # large number of timesteps

    vehicles_list = np.zeros(length)
    vehicles_list[:test_demand] = 1
    return vehicles_list


git_hash = subprocess.check_output(['git', 'rev-parse', 'HEAD']).decode('utf8')

test_demand = 400
timestep = 1 / 60  # minutes
num_iter = 1000
data_filepath = 'council_data.csv'
nash_equilibrium_save_filepath = 'nash_equilibrium.csv'

ne_fobj = open(nash_equilibrium_save_filepath, 'w+')
ne_writer = csv.writer(ne_fobj, delimiter=',')
ne_writer.writerow(["Git hash: " + git_hash])
ne_writer.writerow(["Testcase", "Path", "Average journey time (minutes)", "Average percentage of vehicles on path"])

avg_journey_time_to_dest = {'with tunnel': {'e': 0, 'f': 0}, 'no tunnel': {'e': 0, 'f': 0}}

# set up initial network data: min journey time, count
network_data = NetworkData(timestep)
network_data.load_input_data(data_filepath)
network_data.linear_fit(data_filepath)  # create linear model of journey times vs counts for each edge
network_data.setup_initial_network()

# plot network
plot_network(network_data.nodes_list, network_data.edge_list)
# plot linear model of journey time vs count
plot_linear_model_journey_times(network_data.edge_list, 
                                network_data.fit_params, 
                                network_data.journey_data, 
                                scatter_plot=True, 
                                line_plot=False)

logging.info("Find Nash Equilibria of cases with no tunnel and with tunnel.")
logging.info("============== START ==============")

for testcase in ['no tunnel', 'with tunnel']: 
    logging.info("TESTCASE: {}".format(testcase))
    path_count = dict()
    path_journey_times = dict()

    logging.info("Run convergence test to find Nash Equilibrium...")
    for i in range(num_iter):
        logging.info("Iteration No. = {}".format(i))
        logging.info("Test Demand = {}".format(test_demand))

        if testcase == 'with tunnel':
            network_data.add_tunnel(('a', 'b'), twoway=True)

        vehicles_list = generate_vehicles(test_demand)
        network_data.initialise_counts(vehicles_list)

        logging.info("Start calculation of mean journey times to e and f at Nash Equilibrium...")
        all_journeys = pathfinder(network_data, vehicles_list, timestep, test_demand)

        for vehicle_index, journey_data in enumerate(all_journeys):
            dest, journey_time, path = journey_data
            if tuple(path) not in path_count.keys():
                path_count[tuple(path)] = np.zeros([num_iter])
                path_count[tuple(path)][i] = 1
            else:
                path_count[tuple(path)][i] += 1
            
            if tuple(path) not in path_journey_times.keys():
                path_journey_times[tuple(path)] = np.zeros([num_iter])
                path_journey_times[tuple(path)][i] = journey_time
            else:
                path_journey_times[tuple(path)][i] = journey_time

    # save nash equilibrium
    for path_key, path_count_arr in path_count.items():
        avg_ptc = np.mean(path_count_arr) * 100 / test_demand
        avg_journey_time = np.mean(path_journey_times[path_key])
        ne_writer.writerow([testcase, path_key, avg_journey_time, avg_ptc])

        dest = path_key[-1][-1]
        avg_journey_time_to_dest[testcase][dest] += avg_journey_time * avg_ptc


# Calculate expected fractional improvement due to tunnel
frac_imp_e = fractional_improvement(avg_journey_time_to_dest['no tunnel']['e'], avg_journey_time_to_dest['with tunnel']['e'])
logging.info("Peak Hour Fractional Improvement for Trips going from s to e = {}".format(frac_imp_e))

frac_imp_f = fractional_improvement(avg_journey_time_to_dest['no tunnel']['f'], avg_journey_time_to_dest['with tunnel']['f'])
logging.info("Peak Hour Fractional Improvement for Trips going from s to f = {}".format(frac_imp_f))

ne_fobj.close()
logging.info("============== End ==============")
