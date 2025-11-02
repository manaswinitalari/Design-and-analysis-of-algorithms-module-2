def multiply_matrices(A,B):
    m, n = len(A), len(B[0])
    p = len(B)
    if len(A[0]) != p: raise ValueError("Incompatible")
    C = [[0]*n for _ in range(m)]
    for i in range(m):
        for j in range(n):
            for k in range(p):
                C[i][j] += A[i][k]*B[k][j]
    return C

# Example usage
if __name__ == "__main__":
    A = [[1, 2], [3, 4]]
    B = [[5, 6], [7, 8]]
    result = multiply_matrices(A, B)
    print("Matrix A:")
    for row in A:
        print(row)
    print("Matrix B:")
    for row in B:
        print(row)
    print("Result of A * B:")
    for row in result:
        print(row)
