import tkinter as tk
import pandas as pd
import numpy as np

from topsis_similarity import topsis_similarity
from parameter_optimization import genetic_algorithm
from process_card import generate_process_card

# 生成工艺函数
def generate_process():

    diameter = float(entry_diameter.get())
    thickness = float(entry_thickness.get())
    length = float(entry_length.get())

    precision = 0.05
    batch = 5000

    new_task = [diameter, thickness, length, precision, batch]

    cases = pd.read_csv("cases.csv")

    features = cases[["diameter","thickness","length","precision","batch"]]

    weights = [0.3,0.25,0.2,0.15,0.1]

    data = features.values

    weights = np.array(weights)

    scores = topsis_similarity(data, weights)

    cases["similarity_score"] = scores

    result = cases.sort_values(by="similarity_score",ascending=False)

    best_case = result.iloc[0]

    # AI优化
    best_params = genetic_algorithm()

    draw_speed = round(best_params[0],2)
    anneal_temp = round(best_params[1],2)

    generate_process_card(new_task,best_case,draw_speed,anneal_temp)

    result_label.config(text="工艺卡已生成：process_card.xlsx")


# 创建窗口
window = tk.Tk()
window.title("铜管智能工艺生成系统")
window.geometry("400x300")


# 输入框
tk.Label(window,text="外径(mm)").pack()

entry_diameter = tk.Entry(window)
entry_diameter.pack()

tk.Label(window,text="壁厚(mm)").pack()

entry_thickness = tk.Entry(window)
entry_thickness.pack()

tk.Label(window,text="长度(mm)").pack()

entry_length = tk.Entry(window)
entry_length.pack()


# 按钮
generate_button = tk.Button(window,text="生成工艺卡",command=generate_process)

generate_button.pack(pady=20)


# 结果提示
result_label = tk.Label(window,text="")

result_label.pack()


window.mainloop()