from openpyxl import Workbook
import os

def generate_process_card(task, best_case, draw_speed, anneal_temp):

    material = best_case["material"]
    diameter = task[0]
    thickness = task[1]
    length = task[2]

    process_route = "拉拔 → 退火 → 矫直 → 切断"

    # 创建Excel
    wb = Workbook()
    ws = wb.active
    ws.title = "工艺卡"

    # 写入标题
    ws["A1"] = "铜管生产工艺卡"

    # 写入基本信息
    ws["A3"] = "材料"
    ws["B3"] = material

    ws["A4"] = "外径(mm)"
    ws["B4"] = diameter

    ws["A5"] = "壁厚(mm)"
    ws["B5"] = thickness

    ws["A6"] = "长度(mm)"
    ws["B6"] = length

    # 工艺路线
    ws["A8"] = "工艺路线"
    ws["B8"] = process_route

    # 工艺参数
    ws["A10"] = "拉拔速度(m/min)"
    ws["B10"] = draw_speed

    ws["A11"] = "退火温度(℃)"
    ws["B11"] = anneal_temp

    def get_next_filename():

        i = 1

        while True:

            filename = f"process_card_{i:03d}.xlsx"

            if not os.path.exists(filename):
                return filename

            i += 1

    # 保存文件
    filename = get_next_filename()
    wb.save(filename)

    print("工艺卡已生成:", filename)