import numpy as np
import pytest

from src.network_data import NetworkData


@pytest.fixture()
def expected_no_tunnel():
    expected_adjacency_matrix = np.zeros([7, 7])
    expected_journey_time = np.zeros([7, 7])

    edge_coords = np.array([[3, 5], [6, 0], [6, 1], [0, 2], [1, 3], [3, 2], [2, 3], [2, 4]])

    expected_adjacency_matrix[[*edge_coords.T]] = 1

    expected_journey_time[3, 5] = 0
    expected_journey_time[6, 0] = 1
    expected_journey_time[6, 1] = 0
    expected_journey_time[0, 2] = 1
    expected_journey_time[1, 3] = 1
    expected_journey_time[3, 2] = 1
    expected_journey_time[2, 3] = 2
    expected_journey_time[2, 4] = 3

    return expected_adjacency_matrix, expected_journey_time

@pytest.fixture()
def expected_w_tunnel():
    expected_adjacency_matrix = np.zeros([7, 7])
    expected_journey_time = np.zeros([7, 7])

    edge_coords = np.array([[0, 1], [1, 0], [3, 5], [6, 0], [6, 1], [0, 2], [1, 3], [3, 2], [2, 3], [2, 4]])

    expected_adjacency_matrix[[*edge_coords.T]] = 1

    expected_journey_time[0, 1] = 4
    expected_journey_time[1, 0] = 4
    expected_journey_time[3, 5] = 0
    expected_journey_time[6, 0] = 1
    expected_journey_time[6, 1] = 0
    expected_journey_time[0, 2] = 1
    expected_journey_time[1, 3] = 1
    expected_journey_time[3, 2] = 1
    expected_journey_time[2, 3] = 2
    expected_journey_time[2, 4] = 3

    return expected_adjacency_matrix, expected_journey_time


data_filepath = 'test_data.csv'
timestep = 1
network_data = NetworkData(timestep)


network_data.fit_params = {  # dummy fit params
        ('d', 'f'): (1, 0), 
        ('s', 'a'): (0, 1), 
        ('s', 'b'): (0, 0), 
        ('a', 'c'): (1, 1), 
        ('b', 'd'): (2, 1), 
        ('d', 'c'): (3, 1), 
        ('c', 'd'): (1, 2), 
        ('c', 'e'): (1, 3)
    }


def test_load_input_data():
    network_data.load_input_data(data_filepath)
    expected_nodes = ['a', 'b', 'c', 'd', 'e', 'f', 's']
    expected_edges = {('d', 'f'), ('s', 'a'), ('s', 'b'), ('a', 'c'), 
                      ('b', 'd'), ('d', 'c'), ('c', 'd'), ('c', 'e')}

    assert expected_nodes == network_data.nodes_list
    assert expected_edges == set(network_data.edge_list)


def test_initialise_network(expected_no_tunnel):
    expected_adjacency_matrix_no_tunnel, expected_journey_time = expected_no_tunnel
    network_data.setup_initial_network()
    
    assert np.array_equal(expected_adjacency_matrix_no_tunnel, network_data.adjacency_matrix)
    assert np.array_equal(expected_journey_time, network_data.journey_time)


def test_write():
    vehicles_list = [1, 1, 1, 0, 0]
    network_data.initialise_counts(vehicles_list)
    path = [((6, 0), 1), ((0, 2), 1), ((2, 3), 1), ((3, 5), 1)]

    network_data.write(path)

    expected_count = { 
        ('s', 'a'): np.array([1, 0, 0, 0, 0]),
        ('a', 'c'): np.array([0, 1, 0, 0, 0]), 
        ('c', 'd'): np.array([0, 0, 1, 0, 0]),
        ('d', 'f'): np.array([0, 0, 0, 1, 0]),
        ('b', 'd'): np.array([0, 0, 0, 0, 0]), 
        ('d', 'c'): np.array([0, 0, 0, 0, 0]),
        ('c', 'e'): np.array([0, 0, 0, 0, 0]),
        ('s', 'b'): np.array([0, 0, 0, 0, 0])
    }

    for edge in network_data.edge_list:
        assert np.array_equal(expected_count[edge], network_data.count[edge])

def test_add_tunnel(expected_w_tunnel):
    expected_adjacency_matrix_w_tunnel, expected_journey_time_w_tunnel = expected_w_tunnel
    network_data.add_tunnel(('a', 'b'), twoway=True)

    assert np.array_equal(network_data.adjacency_matrix, expected_adjacency_matrix_w_tunnel)
    assert np.array_equal(network_data.journey_time, expected_journey_time_w_tunnel)
