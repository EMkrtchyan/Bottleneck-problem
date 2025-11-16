def solve_bottleneck_3d(tensor: list) -> list:
    n = len(tensor)  # Assuming cubic tensor n x n x n
    print(f"Tensor size: {n}")
    
    def check_answer(quadruples: list, n_local: int) -> bool:
        if len(quadruples) == n_local:
            first_elements = {a for a, b, c, d in quadruples}
            if len(first_elements) != n_local:
                return False
            second_elements = {b for a, b, c, d in quadruples}
            if len(second_elements) != n_local:
                return False
            third_elements = {c for a, b, c, d in quadruples}
            if len(third_elements) != n_local:
                return False
            return True
        else:
            print("the size of the check is wrong")
            return False
    
    def knock_by_pos(quadruples, quadruple):
        res = [q for q in quadruples if q[0] != quadruple[0] and q[1] != quadruple[1] and q[2] != quadruple[2]]
        return res
    
    def solve(quadruples: list, n_local: int) -> list | None:
        if len(quadruples) < n_local:
            return None
        if check_answer(quadruples[:n_local], n_local):
            return quadruples[:n_local]
        
        pointer = n_local
        while pointer < len(quadruples):
            print(f"pointer:{pointer}")
            print(f"quadruples count:{len(quadruples)}")
            if len(quadruples) <= pointer:
                return None
            chosen = quadruples[pointer]
            check_quadruples = knock_by_pos(quadruples[:pointer], chosen)
            
            if len(check_quadruples) >= n_local - 1:
                solved = solve(check_quadruples, n_local - 1)
                if solved:
                    print(f"Found solution at level {n_local}")
                    result = solved + [chosen]
                    return result
            pointer += 1
        return None
    
    # Build and sort quadruples by efficiency (descending)
    # (i, j, k, value) where i, j, k are indices in the 3D tensor
    quadruples = [(i, j, k, tensor[i][j][k]) 
                  for i in range(n) 
                  for j in range(n) 
                  for k in range(n)]
    quadruples.sort(key=lambda x: x[3], reverse=True)
    print(f"Total quadruples: {len(quadruples)}")
    print(f"Top 10 quadruples: {quadruples[:10]}")
    
    result = solve(quadruples, n)
    return result if result else quadruples[:n]


# Test with a 3D tensor
tensor_3d = [
    [  # Layer 0
        [9, 8, 7],
        [6, 5, 4],
        [3, 2, 1]
    ],
    [  # Layer 1
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ],
    [  # Layer 2
        [5, 6, 7],
        [8, 9, 1],
        [2, 3, 4]
    ]
]

print(f"answer:{solve_bottleneck_3d(tensor_3d)}")