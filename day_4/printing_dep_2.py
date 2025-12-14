import numpy as np
from numpy.typing import NDArray

def num_roll(grid: NDArray[np.int_], i: int, j: int)->int:
    """
    Count the number of rolls of paper in the 8 adjacent cells around (i, j).
    A roll of paper is represented by the value 1 in the grid.
    """
    max_r = grid.shape[0]
    max_c = grid.shape[1]
    sum_rolls = 0

    # Relative neighbor positions: 8 directions around (i, j)
    neighbors = [
        (-1, -1), (-1, 0), (-1, 1), 
        (0, -1), (0,1),
        (1, -1), (1,0 ), (1, 1)
    ]
    for l, c in neighbors:
        # Check bounds before accessing the grid
        if 0<=i+l<max_r and 0<=j+c<max_c:
            if grid[i+l, j+c]==1:
                sum_rolls += 1
    
    return sum_rolls



if __name__ == "__main__":
    with open("printing_dep_input.txt", "r") as f:
        inputs = f.read().splitlines()

    # Convert input into a grid of 0 and 1
    # 0: .
    # 1: @
    grid = np.array([[1 if c == '@' else 0 for c in element] for element in inputs])

    num_roll_acc = 0

    while True:
        mask = [] # accessible rolls to remove
        # Find all currently accessible rolls
        for i in range(grid.shape[0]):
            for j in range(grid.shape[1]):
                if grid[i,j] == 1:
                    forklift = num_roll(grid, i, j)
                    if forklift<4:
                        num_roll_acc +=1
                        mask.append((i,j))

        # If no rolls are accessible in this iteration, we are done
        if not mask:
            break
        # Remove all accessible rolls
        for (i, j) in mask:
            grid[i, j]=0 


    print('Number of accessible rolls', num_roll_acc)
