import os
import msvcrt
from InquirerPy import inquirer

a = None
b = None
h = None
s_r = None
s_ex = None

root = -2.67169988

def f(x):
    return x**3 - 4 * x + 12

def F(x):
    return (x**4)/4 - 2 * (x**2) + 12*x

def info():
    print(f"Функция: f(x) = x**3 - 4 * x + 12")
    print(f"Первообразная: F(x) = (x**4)/4 - 2 * (x**2) + 12* x")
    print(f"Действительный корень: x = {root}")

def calc_rectangles(a, b, h):
    rep = max(1, round((b-a) / h))
    h_real = (b-a) / rep
    res = 0
    for i in range(rep):
        res += h_real * f(a + h_real / 2)
        a += h_real
    return res



while True:
    choice = inquirer.select(
        message="Выберите действие:",
        choices=[
            "Ввод пределов интегрирования",
            "Ввод шага интегрирования",
            "Информация о функции и корне",
            "Численный расчет (метод средних прямоугольников)",
            "Расчет точного значения",
            "Оценка абсолютной и относительной погрешности",
            "Выход из программы"
        ]
    ).execute()

    match choice:
        case "Ввод пределов интегрирования":
            while True:
                try:
                    a = float(input("Введите нижний предел a: "))
                    b = float(input("Введите верхний предел b: "))
                    if a > b:
                        print("Неверный формат ввода. Попробуйте еще раз!")
                    else:
                        s_r = None
                        s_ex = None
                        break
                except ValueError:
                    print("Неверный формат ввода. Попробуйте еще раз!")
            input("Нажмите Enter, чтобы вернуться в меню...\n")

        case "Ввод шага интегрирования":
            while True:
                try:
                    h = float(input("Введите шаг интегрирования: "))
                    if h <= 0:
                        print("Неверный формат ввода. Попробуйте еще раз!")
                    else:
                        s_r = None
                        break
                except ValueError:
                    print("Неверный формат ввода. Попробуйте еще раз!")
            input("Нажмите Enter, чтобы вернуться в меню...\n")

        
        case "Информация о функции и корне":
            info()
            input("Нажмите Enter, чтобы вернуться в меню...\n")
        
        case "Численный расчет (метод средних прямоугольников)":
            if a is None or b is None:
                print("Введите значения a и b")
            elif h is None:
                print("Введите шаг интегрирования")
            elif root >= b:
                print("Численное значение: 0.000000")
                s_r = 0
            else:
                lt = a
                if a <= root:
                    lt = root
                s_r = calc_rectangles(lt, b, h)
                print(f"Численное значение: {s_r:.6f}")
            input("Нажмите Enter, чтобы вернуться в меню...\n")
        
        case "Расчет точного значения":
            if a is None or b is None:
                print("Введите значения a и b")
            else:
                if root >= b:
                    print("Точное значение: 0.000000")
                    s_ex = 0

                else:
                    lt = a
                    if a < root:
                        lt = root
                    a1= F(lt)
                    b1 = F(b)
                    s_ex = b1 - a1
                    print(f"Точное значение: {s_ex:.6f}")
            input("Нажмите Enter, чтобы вернуться в меню...\n")
        
        case "Оценка абсолютной и относительной погрешности":
            if s_r is None or s_ex is None:
                print("Сначала выполните подсчеты")
            else:
                ab_pog = abs(s_ex - s_r)
                if s_ex != 0:
                    ot_pog = (ab_pog / s_ex) * 100
                else:
                    ot_pog = 0
                print(f"Абсолютная погрешность: {ab_pog:.6f}")
                print(f"Относительная погрешность: {ot_pog:.6f} %")
            input("Нажмите Enter, чтобы вернуться в меню...\n")
        
        case "Выход из программы":
            print("Выход из программы...")
            break





