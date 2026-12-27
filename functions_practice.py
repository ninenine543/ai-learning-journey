def average(numbers):
    return sum(numbers) / len(numbers)


def advice(minutes):
    if minutes >= 300:
        return "达到目标，记得休息。"
    elif minutes >= 120:
        return "已经学了不少，继续加油。"
    elif minutes > 0:
        return "开始了就很好，明天继续。"
    else:
        return "请输入一个大于 0 的分钟数。"


week = [300, 280, 310, 250, 300, 290, 300]

print("平均每天：", average(week))
print(advice(150))
print(advice(370))