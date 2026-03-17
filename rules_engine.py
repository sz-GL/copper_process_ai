# 工艺规则推理引擎

def generate_process(diameter, thickness, precision):

    process = []

    # 基础工艺
    process.append("拉拔")

    # 规则1：小直径需要退火
    if diameter <= 10:
        process.append("退火")

    # 规则2：薄壁管需要矫直
    if thickness <= 1:
        process.append("矫直")

    # 规则3：高精度需要增加精整
    if precision <= 0.05:
        process.append("精整")

    # 最后工序
    process.append("切断")

    return process
if __name__ == "__main__":

    diameter = 8
    thickness = 1
    precision = 0.05

    process = generate_process(diameter, thickness, precision)

    print("生成的工艺路线：")

    for step in process:
        print(step)