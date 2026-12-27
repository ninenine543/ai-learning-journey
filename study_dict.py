study = {
    "Python": 300,
    "Linux": 120,
    "数学": 60,
}

study["GitHub"] = 90

print("全部记录：", study)
print("Python 的分钟数：", study["Python"])
print("科目数量：", len(study))
print("总分钟数：", sum(study.values()))

for subject, minutes in study.items():
    print(f"{subject}: {minutes} 分钟")