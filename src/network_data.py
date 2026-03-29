# class containing network data such as journey time and count of each link in the network
# table of timestamps at which each vehicle reaches each node in the network
import numpy as np
import csv
import logging


class NetworkData:
    """Stores information about the traffic network over time.

    Attributes:
        timestep (float): Smallest interval of time in minutes.
        edge_list (list): List of tuples containing start and end node names.
        nodes_list (list): Sorted list of node names on the network.
        journey_data (dict): Dictionary mapping each edge to journey time and count.
        adjacency_matrix (np.array): Adjacency matrix of network.
        journey_times (np.array): Current journey times on network.
        count (dict): Dictionary mapping edges to counts over all time.
        curr_count (dict): Dictionary mapping edges to current count on network.
        fit_params (dict): Dictionary mapping edges to gradient and intercept of its linear journey time model.

    """
    def __init__(self, timestep):
        self.timestep = timestep

    def load_input_data(self, data_filepath):
        """Load nodes and edges."""
        self.edge_list = []
        self.nodes_list = []
        self.journey_data = dict()

        with open(data_filepath) as csvfile:
            reader = csv.DictReader(csvfile)

            for row in reader:
                start, end = row['edge'].split('_')
                edge = (start, end)

                if row['index'] == '0':    
                    self.edge_list.append(edge)

                    self.nodes_list.append(start)
                    self.nodes_list.append(end)
                
                # load in journey time data
                if edge not in self.journey_data.keys():
                    self.journey_data[edge] = []
        
                else:
                    self.journey_data[edge].append((float(row["journey_time"]), float(row["count"])))

        self.nodes_list = sorted(list(set(self.nodes_list)))
        self.node_index = {node: ind for ind, node in enumerate(self.nodes_list)}

    def setup_initial_network(self):
        self.create_adjacency_matrix()
        self.set_initial_journey_times()

    def create_adjacency_matrix(self):
        self.adjacency_matrix = np.zeros([len(self.nodes_list), len(self.nodes_list)], dtype=int)

        for start, end in self.edge_list:
            start_node_index, end_node_index = self.node_index[start], self.node_index[end] 
            self.adjacency_matrix[start_node_index, end_node_index] = 1

    def convert_to_indices(self, alphabet_list):
        """Converts list of alphabets into integers starting from 0."""
        return [ord(letter) - 97 for letter in alphabet_list]

    def set_initial_journey_times(self):
        """Fill adjacency matrix with minimum journey times obtained by linear fitting."""
        self.journey_time = np.zeros([len(self.nodes_list), len(self.nodes_list)], dtype=np.float64)

        for start, end in self.edge_list:
            start_node_index, end_node_index = self.node_index[start], self.node_index[end] 
            self.journey_time[start_node_index, end_node_index] = self.journey_time_linear_fit((start, end), 0)

    def journey_time_linear_fit(self, edge, count):
        """Calculates journey time as a linear function of count for each edge."""
        gradient, intercept = self.fit_params[edge]
        return gradient * count + intercept
    
    def linear_fit(self, datafilepath):
        """Linearly fit the csv data to obtain a linear model of journey time vs count per edge."""
        self.fit_params = {edge: None for edge in self.edge_list}

        for edge in self.edge_list:
            journey_time = [j for j, c in self.journey_data[edge]]
            count = [c for j, c in self.journey_data[edge]]

            gradient, intercept = np.polyfit(count, journey_time, 1)
            self.fit_params[edge] = (gradient, intercept)
    
    def initialise_counts(self, vehicles_list):
        self.count = {edge: np.zeros(len(vehicles_list)) for edge in self.edge_list}

    def update(self, num_timesteps):
        """Gets journey times and count data after a given timelapse."""

        # get count for every edge in network at current time
        self.curr_count = {edge: count[num_timesteps] for edge, count in self.count.items()}

        # update journey times
        for edge in self.edge_list:
            if edge not in [('a', 'b'), ('b', 'a')]:  # keep tunnel journey time fixed
                start_node, end_node = edge
                start_node_index, end_node_index = self.node_index[start_node], self.node_index[end_node] 
                self.journey_time[start_node_index, end_node_index] = self.journey_time_linear_fit(edge, self.curr_count[edge])

    def write(self, path):
        """Write path taken by a vehicle into a time series data."""
        timesteps_start = 0

        for edge_node_indices, journey_time in path:
            edge = (self.nodes_list[edge_node_indices[0]], self.nodes_list[edge_node_indices[1]])
            timesteps_end = int(journey_time // self.timestep)
            self.count[edge][timesteps_start:timesteps_start + timesteps_end] += 1
            timesteps_start += timesteps_end

    def add_tunnel(self, tunnel, twoway=True):
        """Add tunnel to journey time adjacency matrix and adjacency matrix itself."""
        start_node, end_node = tunnel
        start_node_index, end_node_index = self.node_index[start_node], self.node_index[end_node]

        self.edge_list.append(('a', 'b'))
        self.edge_list.append(('b', 'a'))

        logging.debug("Add twoway tunnel to adjacency matrix...")
        self.adjacency_matrix[start_node_index, end_node_index] = 1
        self.adjacency_matrix[end_node_index, start_node_index] = 1

        # always takes 4 minutes to go through tunnel
        logging.info("Set journey time of tunnel to 4 minutes...")
        self.journey_time[start_node_index, end_node_index] = 4
        self.journey_time[end_node_index, start_node_index] = 4

