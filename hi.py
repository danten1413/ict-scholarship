movements = [(0, 1), (1,0), (-1,0), (0, -1)]
matrix_size = 5
matrix = [['.' for _ in range(matrix_size)] for _ in range (matrix_size)]
# ^^ list comprehension
destination = (2,2)

queue = []
visited = []

queue.insert(0, (0,0,0))
while queue:
    current = queue.pop()

    if (current [0], current[1]) in visited:
        continue
    visited.append((current[0], current[1]))

    if (current[0], current[1])== destination:
        print(current[2])
        break

    for movement in movements:
        next = (current[0]+movement[0], current[1]+movement[1])
        if next[0]  >= matrix_size or next[1] >= matrix_size or next[1]<0 or next[0]<0:
            continue

        queue.insert(0, (next[0], next[1], current[2] +1))