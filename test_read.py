import pandas as pd

# 读取案例库
cases = pd.read_csv("cases.csv")

# 输出案例数据
print("案例库内容：")
print(cases)