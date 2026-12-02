import turtle

def draw_line(start, end):
    turtle.penup()
    turtle.goto(start)
    turtle.pendown()
    turtle.goto(end)

def change_window_size(width, height):
    turtle.setup(width, height)

def multiply_coordinates_by_10(coordinates_list):
    result = []
    for sub_list in coordinates_list:
        multiplied_sublist = [item * 10 for item in sub_list]
        result.append(multiplied_sublist)
    return result


def array_to_list(array1) -> list:
    coordinates_list = [list(array) for array in array1]
    return multiply_coordinates_by_10(coordinates_list)

def draw_lines(coords_list):
    for i in range(len(coords_list) - 1):
        draw_line(coords_list[i], coords_list[i + 1])
    turtle.done()

def end_darw(array_list):
    turtle.speed(100)
    change_window_size(1000,1000)
    list1 = array_to_list(array_list)
    draw_lines(list1)


