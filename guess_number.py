import random

secret = random.randint(1, 100)
tries = 0

print("我已经想好了一个 1～100 之间的整数。")

while True:
    guess = int(input("请猜一个数字："))
    tries += 1

    if guess > secret:
        print("太大了，再试一次。")
    elif guess < secret:
        print("太小了，再试一次。")
    else:
        print(f"猜对了！答案就是 {secret}，你一共猜了 {tries} 次。")
        break