def move(grid: list[str], position: list[int], action: int) -> dict:
    """
    Returns the next position as [row, column] and whether the move was blocked.
    """
    # 0 moves up, 1 right, 2 down, and 3 left.
    def row_str_to_list(row: str)->list:
        out = []
        for char in row:
            if char == "S":
                out.append(char)
            elif char == "G":
                out.append(char)
            elif char == "#":
                out.append(0)
            elif char == ".":
                out.append(1)
        return out
    
    matrix = []
    for row in grid:
        matrix.append(row_str_to_list(row))
    print(matrix)
    # positional_encoding = matrix[position[0], position[1]]
    if action == 0:
        if position[0]==0:
            return {"position": position, "blocked": True}
        up = matrix[position[0]-1][position[1]]
        if up:
            return {"position": [position[0]-1,position[1]], "blocked": False}
        else:
            return {"position": position, "blocked": True}
    if action == 1:
        if position[1]+1 >= len(matrix[position[0]]):
            return {"position": position, "blocked": True}
        right = matrix[position[0]][position[1]+1]
        if right:
            return {"position": [position[0],position[1]+1], "blocked": False}
        else:
            return {"position": position, "blocked": True}
    if action == 2:
        if position[0]+1>=len(matrix):
            return {"position": position, "blocked": True}
        down = matrix[position[0]+1][position[1]]
        if down:
            return {"position": [position[0]+1,position[1]], "blocked": False}
        else:
            return {"position": position, "blocked": True}

    if action == 3:
        if position[1]==0:
            return {"position": position, "blocked": True}
        left = matrix[position[0]][position[1]-1]
        if left:
            return {"position": [position[0],position[1]-1], "blocked": False}
        else:
            return {"position": position, "blocked": True}
        
