import numpy as np

# Defino las funciones
def determinante_matriz(A):
    return np.linalg.det(A)

def inversa_matriz(A):
    return np.linalg.inv(A)

# Defino las matrices
A = [[1,2,3],[4,5,6],[7,8,9]]
B = [[9,8,7],[6,5,4],[3,2,1]]
C = [[1,2],[3,4],[5,6]]
D = [[2,2,-5],[3,-3,8],[3,4,3]]

print(determinante_matriz(A))
print(determinante_matriz(B))
print(determinante_matriz(D))
print(inversa_matriz(D))