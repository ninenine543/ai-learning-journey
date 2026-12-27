records = {}


def show_menu():
    print()
    print("===== 学习记录管理器 =====")
    print("1. 添加或更新记录")
    print("2. 查看所有记录")
    print("3. 查看总时长和平均时长")
    print("4. 退出")


def show_records(data):
    if len(data) == 0:
        print("还没有学习记录。")
        return
    for subject, minutes in data.items():2
    print(f"{subject}: {minutes} 分钟")


while True:
    show_menu()
    choice = input("请选择 1-4：")4


    if choice == "1":
        subject = input("科目名称：")
        minutes = int(input("学习了多少分钟："))
        records[subject] = minutes
        print(f"已记录：{subject} {minutes} 分钟")
    elif choice == "2":
        show_records(records)
    elif choice == "3":
        if len(records) == 0:
            print("还没有记录，先选 1 添加。")
        else:
            total = sum(records.values())
            print(f"总时长：{total} 分钟")
            print(f"平均每科：{total / len(records)} 分钟")
    elif choice == "4":
        print("已退出。")
        break
    else:
        print("请输入 1 到 4 之间的数字。")