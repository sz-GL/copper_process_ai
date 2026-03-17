import random


# 目标函数（模拟质量评价函数）
# 在真实系统里，这里可以是质量预测模型
def fitness(draw_speed, anneal_temp):

    # 理想参数（假设）
    ideal_speed = 20
    ideal_temp = 650

    # 计算偏差
    score = -(draw_speed - ideal_speed) ** 2 - (anneal_temp - ideal_temp) ** 2

    return score


# 初始化种群
def init_population(size):

    population = []

    for _ in range(size):

        draw_speed = random.uniform(15, 25)
        anneal_temp = random.uniform(600, 700)

        population.append([draw_speed, anneal_temp])

    return population


# 选择
def selection(population):

    population.sort(key=lambda x: fitness(x[0], x[1]), reverse=True)

    return population[:5]


# 交叉
def crossover(parent1, parent2):

    child1 = [
        (parent1[0] + parent2[0]) / 2,
        parent1[1]
    ]

    child2 = [
        parent2[0],
        (parent1[1] + parent2[1]) / 2
    ]

    return child1, child2


# 变异
def mutation(individual):

    if random.random() < 0.2:

        individual[0] += random.uniform(-1, 1)
        individual[1] += random.uniform(-5, 5)

    return individual


# 遗传算法主函数
def genetic_algorithm():

    population = init_population(10)

    for generation in range(20):

        selected = selection(population)

        new_population = selected.copy()

        while len(new_population) < 10:

            parent1 = random.choice(selected)
            parent2 = random.choice(selected)

            child1, child2 = crossover(parent1, parent2)

            child1 = mutation(child1)
            child2 = mutation(child2)

            new_population.append(child1)
            new_population.append(child2)

        population = new_population[:10]

    best = max(population, key=lambda x: fitness(x[0], x[1]))

    return best


# 测试
if __name__ == "__main__":

    best_params = genetic_algorithm()

    print("优化后的工艺参数：")

    print("拉拔速度 draw_speed:", round(best_params[0], 2))

    print("退火温度 anneal_temp:", round(best_params[1], 2))