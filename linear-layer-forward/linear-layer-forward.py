import numpy as np

def linear_layer_forward(X: list, W: list, b: list) -> list:
    y = []

    for i in range(len(X)):
        row = []

        for k in range(len(b)):
            summation = 0

            for j in range(len(W)):
                summation += X[i][j] * W[j][k]

            row.append(summation + b[k])

        y.append(row)

    return y