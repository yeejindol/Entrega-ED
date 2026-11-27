def minTrioDegree(n: int, edges: list[list[int]]) -> int:
    adjacent = [[False] * (n+1) for _ in range(n+1)]
    degree = [0] * (n+1)

    for u, v in edges:
        adjacent[u][v] = True
        adjacent[v][u] = True
        degree[u] += 1
        degree[v] += 1

    minimun = None

    for a in range(1, n-1):
        for b in range(a+1, n):
            if not adjacent[a][b]:
                continue
            for c in range(b+1, n+1):
                if adjacent[a][c] and adjacent[b][c]:
                    current_degree = degree[a] + degree[b] + degree[c] - 6
                    if minimun is None or current_degree < minimun:
                        minimun = current_degree

                        if minimun is 0:
                            return 0

    return -1 if minimun is None else minimun







if __name__ == "__main__":
    
   print(minTrioDegree(6, [[1, 2], [1, 3], [2, 3], [1, 4], [2, 5], [3, 6], [4, 5], [5, 6]]))  # retorna 3

   print(minTrioDegree(7, [[1, 2], [2, 3], [3, 1], [3, 4], [4, 5], [5, 6], [6, 4], [6, 7]]))   # retorna 1