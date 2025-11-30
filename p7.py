import numpy as np

# -----------------------------------------
# 1. Check Linear Dependence
# -----------------------------------------
def check_linear_dependence(vectors):
    A = np.array(vectors).T
    rank = np.linalg.matrix_rank(A)

    if rank < A.shape[1]:
        print("Vectors are LINEARLY DEPENDENT")
    else:
        print("Vectors are LINEARLY INDEPENDENT")

# -----------------------------------------
# 2. Linear Combination
# -----------------------------------------
def linear_combination(vectors, coeff):
    result = np.zeros(len(vectors[0]))
    for v, c in zip(vectors, coeff):
        result = result + c * v
    return result

# -----------------------------------------
# 3. Transition Matrix (B → C)
# -----------------------------------------
def transition_matrix(B, C):
    B = np.array(B).T
    C = np.array(C).T
    P = np.linalg.inv(C).dot(B)
    return P

# -----------------------------------------
# MAIN
# -----------------------------------------
v1 = np.array([1, 2, 3])
v2 = np.array([2, 4, 6])
v3 = np.array([1, 1, 0])

vectors = [v1, v2, v3]

print("\n1) Linear Dependence:")
check_linear_dependence(vectors)

print("\n2) Linear Combination Example:")
coeff = [2, -1, 3]
print("Result =", linear_combination(vectors, coeff))

print("\n3) Transition Matrix:")
B = [[1,0,0], [0,1,1], [1,1,0]]
C = [[1,2,1], [0,1,0], [2,1,3]]
print(transition_matrix(B, C))
