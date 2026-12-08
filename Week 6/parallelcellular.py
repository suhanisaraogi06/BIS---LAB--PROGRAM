def fitness(x):
    return x * x


def update_cells(cells):
    new_cells = cells.copy()

    for i in range(len(cells)):
        neighbours = [cells[i]]

        if i > 0:
            neighbours.append(cells[i - 1])

        if i < len(cells) - 1:
            neighbours.append(cells[i + 1])

        best = max(neighbours, key=fitness)
        new_cells[i] = best

    return new_cells


cells = [2, 4, 3, 7]
generations = 5

for i in range(generations):
    cells = update_cells(cells)
    print("Generation", i + 1, ":", cells)

best = max(cells, key=fitness)

print("Best solution:", best)
print("Maximum fitness:", fitness(best))