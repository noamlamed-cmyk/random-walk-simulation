from random_walk import *


def assert_continues_direction_unit_range_for_given_pos(pos, new_pos):
    assert np.isclose(np.sqrt(np.sum((new_pos - pos) ** 2)), 1)


def test_continues_direction_unit_range():
    pos_1 = np.array([0, 0])
    new_pos1 = continues_direction_unit_range(pos_1)
    assert_continues_direction_unit_range_for_given_pos(pos_1, new_pos1)
    pos_2 = np.array([1, 1])
    new_pos2 = continues_direction_unit_range(pos_2)
    assert_continues_direction_unit_range_for_given_pos(pos_2, new_pos2)


def test_continues_direction_random_range():
    pos_1 = np.array([0, 0])
    new_pos_1 = continues_direction_random_range(pos_1)
    assert np.isclose(np.sqrt(np.sum(new_pos_1 ** 2)), 1, atol=0.5+1.e-8)
    pos_2 = np.array([1, 1])
    new_pos_2 = continues_direction_random_range(pos_2)
    assert np.isclose(np.sqrt(np.sum((new_pos_2 - 1) ** 2)), 1, atol=0.5+1.e-8)


def test_discrete_direction_unit_range():
    pos_1 = np.array([0, 0])
    new_pos_1 = discrete_direction_unit_range(pos_1)
    assert tuple(new_pos_1.astype(int)) in {(0, 1), (0, -1), (1, 0), (-1, 0)}
    pos_2 = np.array([1, 1])
    new_pos_2 = discrete_direction_unit_range(pos_2)
    assert tuple(new_pos_2.astype(int)) in {(1, 2), (1, 0), (2, 1), (0, 1)}

def test_preferred_discrete_direction():
    loc_1 = preferred_discrete_direction('up', 400)
    assert loc_1 in {(0, 1), (0, -1), (1, 0), (-1, 0)}


def test_preferred_axis_origin_direction():
    pos_1 = np.array([1, 1])
    direct = preferred_axis_origin_direction(pos_1, 14455555554)
    assert direct in [(-1, 0), (0, -1)]


def test_discrete_direction_non_uniform_probability():
    pos_1 = np.array([1, 1])
    pos_2 = np.array([1, 1])
    new_pos_1 = discrete_direction_non_uniform_probability(pos_1, 'up', 10000000)
    assert tuple(new_pos_1.astype(int)) == (1, 2)
    new_pos_2 = discrete_direction_non_uniform_probability(pos_2, 'axis origin', 100000000)
    assert tuple(new_pos_2.astype(int)) in {(1, 0), (0, 1)}

def test_obstacle_on_x_axis():
    pos_1 = np.array([1, 1])
    pos_2 = np.array([6.5, 1])
    direction = obstacle_on_x_axis(pos_1, pos_2, 3)
    assert tuple(pos_1.astype(int)) == tuple(direction.astype(int))
    pos_2 = np.array([-3, 1])
    obstacle = -2
    direction = obstacle_on_x_axis(pos_1, pos_2, obstacle)
    assert tuple(pos_1.astype(int)) == tuple(direction.astype(int))

def test_obstacle_on_y_axis():
    pos_1 = np.array([1, 1])
    pos_2 = np.array([6.5, 4])
    direction = obstacle_on_x_axis(pos_1, pos_2, 3)
    assert tuple(pos_1.astype(int)) == tuple(direction.astype(int))
    pos_2 = np.array([-3, -3])
    obstacle = -2
    direction = obstacle_on_x_axis(pos_1, pos_2, obstacle)
    assert tuple(pos_1.astype(int)) == tuple(direction.astype(int))


def test_cursed_gates():
    list1 = [[["y", 5], [100, 8]], [[1, 0], [100, 8]], [[0, -1], [100, 8]], [[-1, 0], [100, 8]]]
    pos_1 = np.array([1, 0])
    new_pose = cursed_gates(list1, pos_1)
    assert new_pose == [100, 8]
    pos_2 = ([6, 7])
    new_pose = cursed_gates(list1, pos_2)
    assert new_pose == [100, 8]
    list2 = [[["y", -5], [100, 8]], [[1, 0], [100, 8]], [[0, -1], [100, 8]], [[-1, 0], [100, 8]]]
    pos_3 = ([6, -7])
    new_pose = cursed_gates(list2, pos_3)
    assert new_pose == [100, 8]


def test_single_simulate():
    lst_pose_1 = single_simulate(8, continues_direction_unit_range)
    assert len(lst_pose_1) == 8 + 1


def test_simulate_m_times():
    mat = simulate_m_times(100,100, continues_direction_unit_range, 'up', 5,5, obstacle_on_x_axis,  [[(None,None),(None,None)]] )
    assert len(mat) == 100
    assert len(mat[0]) == 100 + 1
