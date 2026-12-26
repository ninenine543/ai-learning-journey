day1 = int(input("第一天学习了多少分钟："))
day2 = int(input("第二天学习了多少分钟："))
day3 = int(input("第三天学习了多少分钟："))

total = day1 + day2 + day3
average = total / 3

print(f"三天一共 {total} 分钟，平均每天 {average} 分钟。")