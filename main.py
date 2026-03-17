import pandas as pd
from weighted_similarity import calculate_similarity
from parameter_optimization import genetic_algorithm
from process_card import generate_process_card

# 读取案例库
cases = pd.read_csv("cases.csv")


# 新任务（模拟生产任务书）
new_task = [8, 1, 2100, 0.05, 5500]

weights = [0.3, 0.25, 0.2, 0.15, 0.1]


# 计算相似度
scores = []

features = cases[["diameter","thickness","length","precision","batch"]]

for index, row in features.iterrows():

    case = row.values

    score = calculate_similarity(case, new_task, weights)

    scores.append(score)


cases["similarity_score"] = scores


# 找最相似案例
result = cases.sort_values(by="similarity_score", ascending=False)

best_case = result.iloc[0]


print("最相似案例：")
print(best_case)


print("\n开始AI优化工艺参数...\n")


# AI优化
best_params = genetic_algorithm()


draw_speed = round(best_params[0],2)

anneal_temp = round(best_params[1],2)


print("最终工艺参数：")

print("拉拔速度:",draw_speed)

print("退火温度:",anneal_temp)

# 生成工艺卡
generate_process_card(new_task, best_case, draw_speed, anneal_temp)