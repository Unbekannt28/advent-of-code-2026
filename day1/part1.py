id_count = {-1: 0}

with open("input.txt", "r") as f:
    for line in f.readlines():
        id = int(line)
        if id not in id_count:
            id_count[id] = 0
        id_count[id] += 1

result = 1

for i in range(3):
    most_common_id = -1
    for id in id_count:
        if id_count[id] > id_count[most_common_id]:
            most_common_id = id
    result *= most_common_id

    id_count.pop(most_common_id)

print(result)