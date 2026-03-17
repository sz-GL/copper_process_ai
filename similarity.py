import pandas as pd
from sklearn.neighbors import NearestNeig

# 1 读取案例库
cases = pd.read_csv("cases.csv")

print("案例库数据：")
print(cases)
print()

# 2 选择用于相似度计算的特征
features = cases[["diameter", "thickness", "length", "precision", "batch"]]

# 3 新生产任务（模拟输入）
new_task = pd.DataFrame([[8, 1, 2100, 0.05, 5500]],
                        columns=["diameter","thickness","length","precision","batch"])
# 4 建立KNN模型
model = NearestNeighbors(n_neighbors=3)

# 5 训练模型
model.fit(features)

# 6 计算最相似案例
distances, indices = model.kneighbors(new_task)

print("最相似案例索引：")
print(indices)

print()
print("最相似的工艺案例：")

similar_cases = cases.iloc[indices[0]]

print(similar_cases)