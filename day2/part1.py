position = 0
color_order = "roygbvroygbv"
current_color = "r"

def get_distance(color1, color2):
    distance = color_order.index(color2) - color_order.index(color1)
    
    if color_order.index(color2) <= color_order.index(color1):
        distance += 6
    
    return distance

with open("input.txt", "r") as f:
    program = f.read()
    for instruction in program:
        distance = get_distance(current_color, instruction)
        position += distance
        current_color = color_order[color_order.index(current_color) + distance]

print(position)