def solve_bottleneck(matrix: list) -> list:
    n = len(matrix)
    print(n)
    
    def check_answer(triple: list, n_local: int) -> bool:
        if len(triple) == n_local:
            first_elements = {a for a, b, c in triple}
            if len(first_elements) != n_local:
                return False
            second_elements = {b for a, b, c in triple} 
            if len(second_elements) != n_local:
                return False
            return True
        else:
            print("the size of the check is wrong")
            return False
    
    def knock_by_pos(triples, triple):
        res = [t for t in triples if t[0] != triple[0] and t[1] != triple[1]]
        return res
    
    def solve(triples: list, n_local: int) -> list | None:
        if len(triples) < n_local:  
            return None
        if check_answer(triples[:n_local], n_local):
            return triples[:n_local]
        
        pointer = n_local
        while pointer < len(triples):
            print(f"pointer:{pointer}")
            print(f"triples:{triples}") 
            if len(triples) <= pointer: 
                return None
            chosen = triples[pointer]
            check_triples = knock_by_pos(triples[:pointer], chosen)
            
            if len(check_triples) >= n_local - 1:  
                solved = solve(check_triples, n_local - 1)
                if solved:
                    print(solved)
                    result = solved + [chosen]  
                    return result
            pointer += 1
        return None
    
    triples = [(i, j, matrix[i][j]) for i in range(n) for j in range(n)]
    triples.sort(key=lambda x: x[2], reverse=True)
    print(triples)
    
    result = solve(triples, n)
    return result if result else triples[:n]

matrix = [
    [9, 1, 4, 8],
    [2, 7, 5, 3],
    [6, 4, 9, 1],
    [3, 8, 2, 7]
]

matrix = [
    [9, 8, 9],
    [5, 0, 5],
    [1, 2, 8]
]
print(f"answer:{solve_bottleneck(matrix)}")