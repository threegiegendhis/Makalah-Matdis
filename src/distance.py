import math

# Domain coordinates
A = [17.40, 63.03]
B = [15.38, 49.09]
C = [24.05, 39.67]
D = [25.94, 20.88]
E = [28.08, 3.31]
F = [37.82, 10.83]
G = [34.09, 26.64]
H = [39.40, 25.71]
I = [46.09, 37.00]
J = [55.31, 45.37]
K = [57.05, 37.57]
L = [52.36, 25.71]
M = [56.40, 27.04]
N = [62.66, 17.84]

labels = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N']
points = [A, B, C, D, E, F, G, H, I, J, K, L, M, N]

n = len(points)

dist_matrix = []
for i in range(n):
    row = [0.0] * n
    dist_matrix.append(row)


for i in range(n):
    for j in range(n):
        if i != j:
            dist_matrix[i][j] = math.dist(points[i], points[j])

if __name__ == "__main__":
    for i in range(n):
        for j in range(n):
            if i != j:
                point_i = labels[i]
                point_j = labels[j]
                distance = dist_matrix[i][j]
                print("Distance", point_i, "->", point_j, ":", round(distance, 2))