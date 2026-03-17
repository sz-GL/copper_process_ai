import pandas as pd
import numpy as np


# 读取案例库
cases = pd.read_csv("cases.csv")


# 选择用于计算相似度的特征
features = cases[["diameter", "thickness", "length", "precision", "batch"]]


# 新生产任务
new_task = np.array([8, 1, 2100, 0.05, 5500])


# 特征权重（可以根据工艺经验调整）
weights = np.array([0.25, 0.25, 0.10, 0.20, 0.20])


# 计算相似度函数
def calculate_similarity(case, new_task, weights):

    diff = abs(case - new_task)

    similarity = 1 / (1 + diff)

    weighted_similarity = similarity * weights

    score = np.sum(weighted_similarity)

    return score


# 计算所有案例的相似度
scores = []

for index, row in features.iterrows():

    case = row.values

    score = calculate_similarity(case, new_task, weights)

    scores.append(score)


cases["similarity_score"] = scores


# 按相似度排序
result = cases.sort_values(by="similarity_score", ascending=False)


print("最相似案例：")

print(result.head(3))