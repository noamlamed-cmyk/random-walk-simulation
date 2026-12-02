from statistic_of_random_walk import *
from printer import *
import json
import argparse


def open_json_file(file_path):
    """This function takes a path to a JSON file, opens it, and verifies its validity. If it's valid, it returns its
    data; otherwise, it raises an exception."""

    try:
        with open(file_path, "r") as file:
            json_data = json.load(file)
        return json_data
    except json.JSONDecodeError:
        raise ValueError("Invalid JSON file")

def check_list_structure(lst: list) -> bool:
    """This function receives a list and checks its validity. The list should consist of a list of lists containing two coordinates, where the first coordinate can be either X or Y. It returns a Boolean value accordingly."""
    if not isinstance(lst, list):
        return False

    for sub_list in lst:
        if not isinstance(sub_list, list) or len(sub_list) != 2:
            return False

        for pair in sub_list:
            if not isinstance(pair, list) or (len(pair) != 2 or (pair[0] != 'y') and (pair[0] != 'x') and (not all(isinstance(x, (int, float)) for x in pair))):
                return False
    return True


def check_all_keys_with_values(data):
    """This function takes the data of a JSON file and verifies that all the required keys exist and have corresponding data. If not, it raises an exception."""
    expected_keys = ["num_simulations", "num_steps_in_simulation", "walk_func", "preferred_direction",
                     "priority_level", "axis_num_obstacle", "obstacle_func", "cursed_gates_lst",
                     "file_name", "statistic_func","printer"]
    for key in expected_keys:
        if key not in data or data[key] is None:
            return False
    return True


def main():
    """This function takes the content of a JSON file and organizes the keys into inputs so that you can execute functions from both the statistics class and the random class."""
    parser = argparse.ArgumentParser(description='To run the program, you need to enter the name of a configuration file. Attached along with the program 1) config description file (description.txt). 2) and example file (config.txt)')
    parser.add_argument('config', type=str)
    args = parser.parse_args()

    data = open_json_file(args.config)
    if not check_all_keys_with_values(data):
        raise TypeError("At least one key is missing or has a None value in the JSON file")

    num_simulations = data['num_simulations']
    num_steps_in_simulation = data['num_steps_in_simulation']
    walk_func = data['walk_func']
    preferred_direction = data['preferred_direction']
    priority_level = data['priority_level']
    axis_num_obstacle = data['axis_num_obstacle']
    obstacle_func = data['obstacle_func']
    cursed_gates_lst = data['cursed_gates_lst']
    file_name = data['file_name']
    statistic_func = data['statistic_func']
    printer = data['printer']

    if not isinstance(num_simulations, int) or not isinstance(num_steps_in_simulation, int):
        raise TypeError("num_simulations and num_steps_in_simulation must be integers")

    walk_name = walk_func
    if walk_func == 'continues_direction_unit_range':
        walk_func = continues_direction_unit_range
    elif walk_func == 'continues_direction_random_range':
        walk_func = continues_direction_random_range
    elif walk_func == 'discrete_direction_unit_range':
        walk_func = discrete_direction_unit_range
    elif walk_func == 'discrete_direction_non_uniform_probability':
        walk_func = discrete_direction_non_uniform_probability
    else:
        raise TypeError('Invalid walk_func')


    if walk_name == 'discrete_direction_non_uniform_probability':
        if preferred_direction in ['up', 'down', 'right', 'left','axis origin']:
            preferred_direction = preferred_direction
        else:
            raise TypeError('Invalid preferred_direction')
        if isinstance(priority_level, int):
            priority_level = priority_level
        else:
            raise TypeError('Invalid priority_level')
    else:
        preferred_direction = 'up'
        priority_level = 1

    if obstacle_func == "obstacle_on_y_axis":
        obstacle_func = obstacle_on_y_axis
    elif obstacle_func == 'obstacle_on_x_axis':
        obstacle_func = obstacle_on_x_axis
    else:
        obstacle_func = lambda x, y, z: y



    if not check_list_structure(cursed_gates_lst):
        cursed_gates_lst = [[(None,None), (None,None)]]


    try:
        mat = simulate_m_times(num_simulations, num_steps_in_simulation, walk_func, preferred_direction, priority_level, axis_num_obstacle, obstacle_func, cursed_gates_lst)
    except ValueError:
        raise SystemExit('Invalid input')
    stat1 = Statistics(mat)

    if printer == "yes":
        end_darw(mat[0])


    if statistic_func == 'get_average_distance_after_n_steps':
        statistic_func = stat1.get_average_distance_after_n_steps
    elif statistic_func == 'get_average_distance_from_axes_after_n_steps':
        statistic_func = stat1.get_average_distance_from_axes_after_n_steps
    elif statistic_func == 'get_side_changes_after_n_steps':
        statistic_func = stat1.get_side_changes_after_n_steps
    elif statistic_func in ('run_until_radius_bigger_than_10', 'average_of_runs_until_radius_bigger_than_10'):
        statistic_func = stat1.run_until_radius_bigger_than_10
    else:
        raise TypeError('Invalid statistic_func')

    try:
        stat1.plot_average_after_n_steps(statistic_func, file_name)
    except ValueError:
        print('Invalid input')


if __name__ == '__main__':
    main()

