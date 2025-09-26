import time
import random

print("Привіт.Вітаю у грі «Вгадай число»🎰.Перед початком гри введіть,будь ласка,свій нікнейм.")
#авторизація
nickname = input("Nickname: ")

#інструкція до гри
print(f"Привіт, {nickname}! Чи знайомий/ма ти із правилами гри?")
answer = input("Відповідь 'так' or 'ні': ").lower()
if answer == "ні":
   print("Мета гри - вгадати число (від 1 до 50)."
       "\nПісля кожної спроби комп'ютер підкаже, чи варто наступного разу вказати більше чи менше число."
       "\nКожна спроба враховується у вашому рахунку."
       "\nЩоб зупинити поточну гру, введіть 'стоп'"
       "\nА тепер почнемо захоплюючу гру!")
elif answer == "так":
  print("Чудово,тоді розпочинаємо")

# гра
while answer != "стоп":
    print("^" * 60, "\n")
    score = 0
    number = random.randint(1,50)
    test = [str(number), "стоп"]
    answer = input("Запропонуй своє число: ").lower()
    while answer not in test:
        if answer.isdigit():
            answer = int(answer)
            if 1 <= answer <= 50:
                score += 1
                if int(answer) < number:
                    print("Введи більше число.")
                elif int(answer) > number:
                    print("Спробуйте вписати менше число.")
                answer = input("Запропонуйте ще варіант: ").lower()
            else:
                answer = input("Try again: ").lower()
        else:
           answer = input("Try again: ").lower()
    if answer == str(number):
        print("🎉 Вітаю! Ти виграв/ла!"
              f"\nВаш рахунок {score}. Чи бажаєте зіграти ще раз?")
    elif answer == "стоп": break
    answer = input("Введіть 'стоп' щоб закінчити гру. Введіть будь-що інше аби продовжити гру: ")


