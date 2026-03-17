import numpy as np


def topsis_similarity(data, weights):

    # 1 归一化
    norm_data = data / np.sqrt((data ** 2).sum(axis=0))

    # 2 加权
    weighted_data = norm_data * weights

    # 3 正理想解
    ideal_best = weighted_data.max(axis=0)

    # 4 负理想解
    ideal_worst = weighted_data.min(axis=0)

    # 5 距离计算
    dist_best = np.sqrt(((weighted_data - ideal_best) ** 2).sum(axis=1))
    dist_worst = np.sqrt(((weighted_data - ideal_worst) ** 2).sum(axis=1))

    # 6 贴近度
    score = dist_worst / (dist_best + dist_worst)

    return score