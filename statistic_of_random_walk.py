import matplotlib.pyplot as plt
import numpy as np
from random_walk import *


class Statistics:
    """This class takes a matrix of walks from the 'Random' class, and performs manipulations on it to generate statistics about the walks."""
    def __init__(self, matrix):
        self.matrix = matrix

    def get_average_distance_after_n_steps(self) -> list:
        """This function checks the average distance from the origin after a given number of steps."""
        distance_matrix = np.sqrt(np.sum(np.array(self.matrix) ** 2, 2))
        distance_matrix = np.average(distance_matrix, axis=0)
        return distance_matrix

    def get_average_distance_from_axes_after_n_steps(self) -> list:
        """This function checks the average distance from the x-axis and the y-axis after a certain number of steps."""
        distance_matrix = np.average(np.abs(self.matrix), axis=0)
        return distance_matrix


    def get_side_changes_after_n_steps(self) -> list:
        """This function checks the number of intersections of the y-axis after a certain number of steps."""
        side_matrix = np.sign(np.array(self.matrix)[:, :, 1])
        is_crossed = (side_matrix[:, 2:] - side_matrix[:, 1:-1]) != 0
        num_crosses_until_n = np.cumsum(is_crossed, axis=1)
        return np.average(num_crosses_until_n, 0)

    def run_until_radius_bigger_than_10(self) :
        """This function checks the average number of steps required to exit a radius of 10."""
        average_lst = []
        for j in range(len(self.matrix)-1):
            i = 0
            while i < len(self.matrix[1]) and np.sqrt(np.sum(self.matrix[j][i] ** 2)) < 10:
                i += 1
            if i - 1 < len(self.matrix[1]):
                average_lst.append(i)
            else:
                pass
        if average_lst == []:
            return 'didt reach to 10'
        else:
             return np.mean(average_lst)


    def plot_average_after_n_steps(self, statistic_func: Callable, file_name: str):
        """This function takes the desired statistics and a path to save the document, and returns a file with a graph
        or data of the saved statistics in the given path."""
        if statistic_func == self.run_until_radius_bigger_than_10:
            average_times = statistic_func()
            with open(f'{file_name}.txt', 'w') as file:
                file.write(str(average_times))
        else:
            average_distance = statistic_func()
            if statistic_func == self.get_average_distance_from_axes_after_n_steps:
                average_distance = np.asarray(average_distance)
                plt.plot(average_distance[:, 0], color='blue', label='|x| (distance from the y-axis)')
                plt.plot(average_distance[:, 1], color='red', label='|y| (distance from the x-axis)')
                plt.legend()
            else:
                plt.plot(average_distance)
            plt.title(f'Average over {len(self.matrix)} simulations after 1...{len(self.matrix[0])-1} steps:')
            plt.xlabel('Num steps')
            if statistic_func == self.get_side_changes_after_n_steps:
                plt.ylabel('Num side change')
            elif statistic_func == self.get_average_distance_from_axes_after_n_steps:
                plt.ylabel('Average distance from the axes')
            elif statistic_func == self.get_average_distance_after_n_steps:
                plt.ylabel('Distance from the beginning point')
            plt.savefig(file_name)



