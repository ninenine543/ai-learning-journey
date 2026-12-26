minutes = int(input("今天学习了多少分钟："))

if minutes >= 300:
    print("达到今天的 300 分钟目标，很厉害，记得休息。")
elif minutes >= 120:
    print("已经学了不少，继续加油。")
elif minutes > 0:
    print("开始了就很好，明天继续。")
else:
    print("请输入一个大于 0 的分钟数。")