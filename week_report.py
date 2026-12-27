minutes = [300, 280, 310, 250, 300, 290, 300]

print("这周的学习分钟数：", minutes)
print("总分钟数：", sum(minutes))
print("平均分钟数：", sum(minutes) / len(minutes))
print("最多的一天：", max(minutes))
print("最少的一天：", min(minutes))

for m in minutes:
    print(f"今天学习了 {m} 分钟")