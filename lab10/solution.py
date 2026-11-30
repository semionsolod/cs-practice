import numpy as np


def make_table(rows: int, columns: int) -> list[list[int]]:
    return np.arange(rows * columns).reshape(rows, columns).tolist()

def rectangle(matrix: list[list[float]],  row_start: int,  row_stop: int, column_start: int, column_stop: int ) -> list[list[float]]: 
    arr = np.array(matrix)  
    f = arr[row_start:row_stop, column_start:column_stop]  
    return f.tolist()  

def replace_rectangle(matrix: list[list[float]],row_start: int,row_stop: int,\
column_start: int,column_stop: int,value: float) -> list[list[float]]:
    arr = np.array(matrix, dtype=float)
    new_arr = original_array.copy()
    new_arr[row_start:row_stop, column_start:column_stop] = value
    return new_arr.tolist()


def matrix_vector_product(matrix: list[list[float]],vector: list[float]) -> list[float]:
    matrix_arr = np.array(matrix)
    vector_arr = np.array(vector)
    product = matrix_arr @ vector_arr
    return product.tolist()


def matrix_multiply(left: list[list[float]],right: list[list[float]]) -> list[list[float]]:
    left_arr = np.array(left)
    right_arr = np.array(right)
    product = left_arr @ right_arr
    return product.tolist()


def transpose_matrix(matrix: list[list[float]]) -> list[list[float]]:
    arr = np.array(matrix)
    transp = arr.T
    return transp.tolist()


def solve_system(matrix: list[list[float]], vector: list[float]) -> list[float]:
    coeff = np.array(matrix, dtype=float)
    right = np.array(vector, dtype=float)
    s = np.linalg.solve(coeff, right)
    round_s = np.round(solution, 6)
    return round_s.tolist()


def tensor_channel_mean(tensor: list) -> list:
    arr = np.array(tensor)
    channel_means = arr.mean(axis=-1)
    return channel_means.tolist()


def point_distance(first: list[float], second: list[float]) -> float:
    first_p = np.array(first, dtype=float)
    second_p = np.array(second, dtype=float)
    diff = first_p - second_p
    dist = np.linalg.norm(diff)
    round_dist = round(float(dist), 6)
    return round_dist
