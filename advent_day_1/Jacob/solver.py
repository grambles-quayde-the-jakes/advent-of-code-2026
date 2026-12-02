with open("input.txt", "r") as input_file:
    ids = [int(line.strip()) for line in input_file.readlines()]

id_counts = {}

for id in ids:
    if id not in id_counts:
        id_counts[id] = 1
        continue

    id_counts[id] += 1

top_ids = sorted(id_counts.items(), key=lambda item: item[1], reverse=True)[:3]

accumulator = 1
for id, _ in top_ids:
    accumulator *= id

print(accumulator)
