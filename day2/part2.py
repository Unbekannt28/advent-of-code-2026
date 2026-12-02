position = 0
instructions_not_included = 0

with open("input.txt", "r") as f:
    program = f.read()

    for i, instruction in enumerate("rvbgyo"):
        if program.count(instruction) == 0:
            instructions_not_included += 1
            continue

        if instruction != "r":
            position -= 1
        
        position -= instructions_not_included
        instructions_not_included = 0
        position += (program.count(instruction)*6)

print(position)