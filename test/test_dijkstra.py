import pytest
import logging

logging.basicConfig(filename='test.log', 
                    filemode='w',
                    level=logging.DEBUG)

import numpy as np

from src.dijkstra import dijkstra


def test_dijkstra_basic():
    expected_optimal_paths = [[((6, 0), 1.0)], 
                             [((6, 0), 1.0), ((0, 1), 1.0)], 
                             [((6, 2), 1.0)], 
                             [((6, 3), 1.0)], 
                             [((6, 4), 1.0)], 
                             [((6, 5), 1.0)], 
                             []]
    expected_min_journey_time = [1.0, 2.0, 1.0, 1.0, 1.0, 1.0, 0]

    nodes_list = ['a', 'b', 'c', 'd', 'e', 'f', 's']
    journey_time = np.ones([7, 7], dtype=np.float64)
    journey_time[6, 1] = 0
    source_index = 6

    optimal_paths, min_journey_time = dijkstra(journey_time, nodes_list, source_index=source_index)

    assert np.array_equal(expected_optimal_paths, optimal_paths)
    assert np.array_equal(expected_min_journey_time, min_journey_time)
