import matplotlib.pyplot as plt
import csv
import itertools
import numpy as np
from scipy.optimize import curve_fit


def plot_linear_model_journey_times(edge_list, fit_params, journey_data, scatter_plot=True, line_plot=False):
    fig, ax = plt.subplots()

    for edge in edge_list:
        journey_time = [journey_data for journey_data, count in journey_data[edge]]
        count = [count for journey_data, count in journey_data[edge]]

        gradient, intercept = fit_params[edge]
        fit_function = gradient * np.array(count) + intercept

        if scatter_plot:
            ax.scatter(count, journey_time, label="{}: gradient = {}, intercept = {}".format(edge, gradient, intercept))

        elif line_plot:
            plt.plot(count, journey_time, label="{}: gradient = {}, intercept = {}".format(edge, gradient, intercept))
        
        # plot fitting function
        plt.plot(count, fit_function)

    plt.xlabel('count')
    plt.ylabel('journey time(minutes)') 

    plt.legend()    
    plt.show()