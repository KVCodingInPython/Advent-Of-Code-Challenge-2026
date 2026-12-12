def create_matrix(filename):
    matrix = []
    with open(filename, 'r') as file:   
            for line in file:
                line = line.strip()
                if not line:
                     continue
                row = [1 if char == '#' else 0 for char in line.strip()]
                matrix.append(row)
    return matrix




matrix = create_matrix("grid.txt")
test_matrix = create_matrix("testexample_advent_of_codeday4")
print(len(matrix))
print(len(matrix[0]))

print(len(test_matrix))
print(len(test_matrix[0]))
def count_squares_in_graph(matrix):
    count = 0
    rows = len(matrix)
    cols = len(matrix[0])
    dr, dc = [0, 1, 1, 0], [1, 1, 0, 0] # Go down, right, and down-left, down-right to check for all possible squares in grid (corners)
    for i in range(rows):
         for j in range(cols):
              if matrix[i][j] == 1:
                     # Check if our corner is a top-left corner of a square by checking its current position in the grid
                    if i == rows - 1 or j == cols - 1:
                        continue
                    s = 1
                    # Check if a square can be formed starting from this point
                    while i + s < rows and j + s < cols:
                    
                        if matrix[i][j + s] == 1 and matrix[i + s][j] == 1 and matrix[i + s][j + s] == 1:
                             count += 1

                        s += 1

            
                        
                

    return count


def count_rotated_squares_in_graph(matrix):
    count = 0
    rows = len(matrix)
    cols = len(matrix[0])
    visited_squares = set() # Keep track of visited squares to avoid double counting
    visited = set() # Keep track of visited vertices to avoid double counting
    for i in range(rows):
        for j in range(cols):
            if matrix[i][j] == 1:
                visited.add((i, j))
                 

    for vertex_1 in visited:
        for vertex_2 in visited:
            if vertex_1 == vertex_2:
                continue
            x1, y1 = vertex_1
            x2, y2 = vertex_2

            dr = x2 - x1
            dc = y2 - y1

            rotated_90_degrees_cw_x, rotated_90_degrees_cw_y = - 1 * dc, dr

            vertex_3 = (x1 + rotated_90_degrees_cw_x, y1 + rotated_90_degrees_cw_y)
            vertex_4 = (x2 + rotated_90_degrees_cw_x, y2 + rotated_90_degrees_cw_y)

            if vertex_3 in visited and vertex_4 in visited:
                square = tuple(sorted([vertex_1, vertex_2, vertex_3, vertex_4]))
                print(f"Square found: {square}")
                if square not in visited_squares:
                    visited_squares.add(square)
                    count += 1
                    continue  # Break to avoid counting the same square multiple times


            
            rotated_90_degrees_acw_x, rotated_90_degrees_acw_y = dc, -1 * dr
            vertex_3 = (x1 + rotated_90_degrees_acw_x, y1 + rotated_90_degrees_acw_y)
            vertex_4 = (x2 + rotated_90_degrees_acw_x, y2 + rotated_90_degrees_acw_y)

            if vertex_3 in visited and vertex_4 in visited:
                square = tuple(sorted([vertex_1, vertex_2, vertex_3, vertex_4]))
                print(f"Square found: {square}")
                if square not in visited_squares:
                    visited_squares.add(square)
                    count += 1

    return count 


print(count_squares_in_graph(test_matrix))
print(count_squares_in_graph(matrix))

print(count_rotated_squares_in_graph(test_matrix))
print(count_rotated_squares_in_graph(matrix))










