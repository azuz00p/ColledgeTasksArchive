import tasks
from datetime import *


# Шаблон для расширения
"""
    def H0000(day):
            while True:
                print("______________________________________________________", f"Выбрана дата: {day}", sep="\n")
                task = input("Введите номер задания(1-3, 0 для возвращения): ")
                if task == "0":
                    print("Возвращение к выбору даты...")
                    break
                elif task == "1":
                    ...
                elif task == "2":
                    ...
                elif task == "3":
                    ...
                else:
                    print("Некорректный ввод")
"""

class Hub():
    def welcom():
        print("______________________________________________________",
            *["__        __  _____   _        ____    ___    __  __   _____ ",
            "\\ \\      / / | ____| | |      / ___|  / _ \\  |  \\/  | | ____|",
            " \\ \\ /\\ / /  |  _|   | |     | |     | | | | | |\\/| | |  _|",
            "  \\ V  V /   | |___  | |___  | |___  | |_| | | |  | | | |___ ",
            "   \\_/\\_/    |_____| |_____|  \\____|  \\___/  |_|  |_| |_____|"], sep="\n")

    def days():
        print("Доступные даты:",
              *["|Сентябрь: |24.09| |25.09| |29.09|", "|Октябрь:  |02.10| |05.10| |12.10| |16.10| |19.10| |21.10| |23.10| |27.10| |28.10| |30.10|",
                "|Ноябрь:   |02.11| |06.11| |16.11| |17.11| |19.11| |23.11| |24.11| |26.11| |30.11|", "|Декабрь:  |01.12| |03.12| |04.12| |07.12|"], sep="\n")
        
    def H2409(day):
        while True:
            print("______________________________________________________", f"Выбрана дата: {day}", sep="\n")
            task = input("Введите номер задания(1-3, 0 для возвращения): ")
            if task == "0":
                print("Возвращение к выбору даты...")
                break
            elif task == "1":
                tasks.T2409.task1(input())
            elif task == "2":
                tasks.T2409.task2(int(input()), int(input()), int(input()), int(input()))
            elif task == "3":
                tasks.T2409.task3()
            else:
                print("Некорректный ввод")

    def H2509(day):
        while True:
            print("______________________________________________________", f"Выбрана дата: {day}", sep="\n")
            task = input("Введите номер задания(1-5, 0 для возвращения): ")
            if task == "0":
                print("Возвращение к выбору даты...")
                break
            elif task == "1":
                tasks.T2509.task1(int(input()), int(input()))
            elif task == "2":
                if input("Хотите вставить свои числа? (Y/N) ").upper() == "Y":
                    tasks.T2509.task2(int(input()), int(input()))
                else:
                    tasks.T2509.task2()
            elif task == "3":
                tasks.T2509.task3(int(input("Введите стоимость(рубли): ")), int(input("Введите стоимость(копейки): ")), int(input("Введите количество: ")))
            elif task == "4":
                tasks.T2509.task4(int(input("Введите трёхзначное число: ")))
            elif task == "5":
                tasks.T2509.task5(int(input("Введите число: ")))
            else:
                print("Некорректный ввод")

    def H2909(day):
        while True:
            print("______________________________________________________", f"Выбрана дата: {day}", sep="\n")
            task = input("Введите номер задания(1-2, 0 для возвращения): ")
            if task == "0":
                print("Возвращение к выбору даты...")
                break
            elif task == "1":
                tasks.T2909.task1(int(input()))
            elif task == "2":
                tasks.T2909.task2(int(input()), input())
            else:
                print("Некорректный ввод")

    def H0210(day):
        while True:
            print("______________________________________________________", f"Выбрана дата: {day}", sep="\n")
            task = input("Введите номер задания(1, 0 для возвращения): ")
            if task == "0":
                print("Возвращение к выбору даты...")
                break
            elif task == "1":
                tasks.T0210.task1(input(), int(input()))
            else:
                print("Некорректный ввод")

    def H0510(day):
            while True:
                print("______________________________________________________", f"Выбрана дата: {day}", sep="\n")
                task = input("Введите номер задания(1-4, 0 для возвращения): ")
                if task == "0":
                    print("Возвращение к выбору даты...")
                    break
                elif task == "1":
                    if input("Хотите ввести свои данные? (Y/N)").upper() == "Y":
                        tasks.T0510.task1(input(), True if input().lower() in ["true", "yes", "да"] else False, True if input().lower() in ["true", "yes", "да"] else False, True if input().lower() in ["true", "yes", "да"] else False)
                    else:
                        tasks.T0510.task1()
                elif task == "2":
                    tasks.T0510.task2(int(input()), int(input()), True if input().lower() in ["true", "yes", "да"] else False)
                elif task == "3":
                    tasks.T0510.task3(int(input()))
                elif task == "4":
                    tasks.T0510.task4(int(input()))
                else:
                    print("Некорректный ввод")

    def H1210(day):
            while True:
                print("______________________________________________________", f"Выбрана дата: {day}", sep="\n")
                task = input("Введите номер задания(1, 0 для возвращения): ")
                if task == "0":
                    print("Возвращение к выбору даты...")
                    break
                elif task == "1":
                    tasks.T1210.task1(int(input()) if input("Хотите ввести своё число? (Y/N) ").lower() == "y" else 10)
                else:
                    print("Некорректный ввод")

    def H1610(day):
            while True:
                print("______________________________________________________", f"Выбрана дата: {day}", sep="\n")
                task = input("Введите номер задания(1-3, 0 для возвращения): ")
                if task == "0":
                    print("Возвращение к выбору даты...")
                    break
                elif task == "1":
                    tasks.T1610.task1(int(input()))
                elif task == "2":
                    tasks.T1610.task2()
                elif task == "3":
                    tasks.T1610.task3(int(input()) if input("Хотите ввести своё число? (Y/N) ").lower() == "y" else 50)
                else:
                    print("Некорректный ввод")

    def H1910(day):
            while True:
                print("______________________________________________________", f"Выбрана дата: {day}", sep="\n")
                task = input("Введите номер задания(1-3, 0 для возвращения): ")
                if task == "0":
                    print("Возвращение к выбору даты...")
                    break
                elif task == "1":
                    tasks.T1910.task1(input(), input())
                elif task == "2":
                    tasks.T1910.task2(input())
                elif task == "3":
                    tasks.T1910.task3(input(), input())
                else:
                    print("Некорректный ввод")

    def H2110(day):
            while True:
                print("______________________________________________________", f"Выбрана дата: {day}", sep="\n")
                task = input("Введите номер задания(1, 0 для возвращения): ")
                if task == "0":
                    print("Возвращение к выбору даты...")
                    break
                elif task == "1":
                    tasks.T2110.task1(input("Выберите действие со строкой:\n1. Привести к верхнему регистру\n2. Проверить строчку на ввод слова 'да'\n3. Сделать только первую букву заглавной\n4. Инвертировать регистр\n5. Убрать лишние пробелы по краям\n6. Убрать пробелы только слева\n7. Убрать пробелы только страва\n"), input("Введите строку: "))
                else:
                    print("Некорректный ввод")

    def H2310(day):
            while True:
                print("______________________________________________________", f"Выбрана дата: {day}", sep="\n")
                task = input("Введите номер задания(1, 0 для возвращения): ")
                if task == "0":
                    print("Возвращение к выбору даты...")
                    break
                elif task == "1":
                    tasks.T2310.task1(int(input()))
                else:
                    print("Некорректный ввод")

    def H2710(day):
        while True:
            print("______________________________________________________", f"Выбрана дата: {day}", sep="\n")
            task = input("Введите номер задания(1-3, 0 для возвращения): ")
            if task == "0":
                print("Возвращение к выбору даты...")
                break
            elif task == "1":
                if input("Хотите ввести свой список? (Y/N) ").lower() == "y":
                    tasks.T2710.task1(input("Введите разделитель строки для split(): "), input("Введите строку для преобразования в список: "))
                else:
                    tasks.T2710.task1()
            elif task == "2":
                if input("Хотите ввести свой список? (Y/N) ").lower() == "y":
                    tasks.T2710.task2(input("Введите разделитель строки для split(): "), input("Введите строку для преобразования в список: "))
                else:
                    tasks.T2710.task2()
            elif task == "3":
                if input("Хотите ввести свой список? (Y/N) ").lower() == "y":
                    tasks.T2710.task3(input("Введите разделитель строки для split(): "), input("Введите строку для преобразования в список: "))
                else:
                    tasks.T2710.task3()
            else:
                print("Некорректный ввод")

    def H2810(day):
            while True:
                print("______________________________________________________", f"Выбрана дата: {day}", sep="\n")
                task = input("Введите номер задания(1-2, 0 для возвращения): ")
                if task == "0":
                    print("Возвращение к выбору даты...")
                    break
                elif task == "1":
                    tasks.T2810.task1(int(input()))
                elif task == "2":
                    tasks.T2810.task2(int(input()))
                else:
                    print("Некорректный ввод")

    def H3010(day):
            while True:
                print("______________________________________________________", f"Выбрана дата: {day}", sep="\n")
                task = input("Введите номер задания(1, 0 для возвращения): ")
                if task == "0":
                    print("Возвращение к выбору даты...")
                    break
                elif task == "1":
                    tasks.T3010.task1(int(input()))
                else:
                    print("Некорректный ввод")

    def H0211(day):
            while True:
                print("______________________________________________________", f"Выбрана дата: {day}", sep="\n")
                task = input("Введите номер задания(1, 0 для возвращения): ")
                if task == "0":
                    print("Возвращение к выбору даты...")
                    break
                elif task == "1":
                    if input("Хотите ввести свой список? (Y/N) ").lower() == "y":
                        tasks.T0211.task1(input("Введите разделитель строки для split(): "), input("Введите строку для преобразования в список: "))
                    else:
                        tasks.T0211.task1()
                else:
                    print("Некорректный ввод")

    def H0611(day):
            while True:
                print("______________________________________________________", f"Выбрана дата: {day}", sep="\n")
                task = input("Введите номер задания(1, 0 для возвращения): ")
                if task == "0":
                    print("Возвращение к выбору даты...")
                    break
                elif task == "1":
                    if input("Хотите ввести свой список? (Y/N) ").lower() == "y":
                        tasks.T0611.task1(input("Введите разделитель строки для split(): "), input("Введите строку для преобразования в список: "))
                    else:
                        tasks.T0611.task1()
                else:
                    print("Некорректный ввод")

    def H1611(day):
            while True:
                print("______________________________________________________", f"Выбрана дата: {day}", sep="\n")
                task = input("Введите номер задания(1, 0 для возвращения): ")
                if task == "0":
                    print("Возвращение к выбору даты...")
                    break
                elif task == "1":
                    tasks.T1611.task1()
                else:
                    print("Некорректный ввод")

    def H1711(day):
            while True:
                print("______________________________________________________", f"Выбрана дата: {day}", sep="\n")
                task = input("Введите номер задания(1-5, 0 для возвращения): ")
                if task == "0":
                    print("Возвращение к выбору даты...")
                    break
                elif task == "1":
                    tasks.T1711.task1()
                elif task == "2":
                    tasks.T1711.task2()
                elif task == "3":
                    tasks.T1711.task3()
                elif task == "4":
                    tasks.T1711.task4()
                elif task == "5":
                    tasks.T1711.task5()
                else:
                    print("Некорректный ввод")

    def H1911(day):
            while True:
                print("______________________________________________________", f"Выбрана дата: {day}", sep="\n")
                task = input("Введите номер задания(1-5, 0 для возвращения): ")
                if task == "0":
                    print("Возвращение к выбору даты...")
                    break
                elif task == "1":
                    tasks.T1911.task1()
                elif task == "2":
                    tasks.T1911.task2()
                elif task == "3":
                    tasks.T1911.task3()
                elif task == "4":
                    tasks.T1911.task4()
                elif task == "5":
                    tasks.T1911.task5()
                else:
                    print("Некорректный ввод")

    def H2311(day):
            while True:
                print("______________________________________________________", f"Выбрана дата: {day}", sep="\n")
                task = input("Введите номер задания(1-2, 0 для возвращения): ")
                if task == "0":
                    print("Возвращение к выбору даты...")
                    break
                elif task == "1":
                    tasks.T2311.task1(int(input()), int(input()))
                elif task == "2":
                    tasks.T2311.task2(int(input()))
                else:
                    print("Некорректный ввод")

    def H2411(day):
            while True:
                print("______________________________________________________", f"Выбрана дата: {day}", sep="\n")
                task = input("Введите номер задания(1-3, 0 для возвращения): ")
                if task == "0":
                    print("Возвращение к выбору даты...")
                    break
                elif task == "1":
                    tasks.T2411.task1(float(input()))
                elif task == "2":
                    tasks.T2411.task2(float(input()))
                elif task == "3":
                    tasks.T2411.task3(int(input()), int(input()))
                else:
                    print("Некорректный ввод")

    def H2611(day):
            while True:
                print("______________________________________________________", f"Выбрана дата: {day}", sep="\n")
                task = input("Введите номер задания(1-5, 0 для возвращения): ")
                if task == "0":
                    print("Возвращение к выбору даты...")
                    break
                elif task == "1":
                    tasks.T2611.task1()
                elif task == "2":
                    tasks.T2611.task2()
                elif task == "3":
                    tasks.T2611.task3()
                elif task == "4":
                    if input("Хотите задать собственный список? (Y/N): ").lower() == "y":
                        lst, fruit = [], input("Введите желаемый фрукт(0 для завершения): ")
                        while fruit != "0":
                            lst.append(fruit)
                        tasks.T2611.task4(lst)
                    else:
                        tasks.T2611.task4()
                elif task == "5":
                    tasks.T2611.task5()
                else:
                    print("Некорректный ввод")

    def H3011(day):
            while True:
                print("______________________________________________________", f"Выбрана дата: {day}", sep="\n")
                task = input("Введите номер задания(1-2, 0 для возвращения): ")
                if task == "0":
                    print("Возвращение к выбору даты...")
                    break
                elif task == "1":
                    tasks.T3011.task1()
                elif task == "2":
                    tasks.T3011.task2()
                else:
                    print("Некорректный ввод")

    def H0112(day):
            while True:
                print("______________________________________________________", f"Выбрана дата: {day}", sep="\n")
                task = input("Введите номер задания(1-2, 0 для возвращения): ")
                if task == "0":
                    print("Возвращение к выбору даты...")
                    break
                elif task == "1":
                    tasks.T0112.task1()
                elif task == "2":
                    tasks.T0112.task2()
                else:
                    print("Некорректный ввод")

    def H0312(day):
            while True:
                print("______________________________________________________", f"Выбрана дата: {day}", sep="\n")
                task = input("Введите номер задания(1-3, 0 для возвращения): ")
                if task == "0":
                    print("Возвращение к выбору даты...")
                    break
                elif task == "1":
                    tasks.T0312.task1()
                elif task == "2":
                    tasks.T0312.task2()
                elif task == "3":
                    tasks.T0312.task3()
                else:
                    print("Некорректный ввод")

    def H0412(day):
            while True:
                print("______________________________________________________", f"Выбрана дата: {day}", sep="\n")
                task = input("Введите номер задания(1-5, 0 для возвращения): ")
                if task == "0":
                    print("Возвращение к выбору даты...")
                    break
                elif task == "1":
                    tasks.T0412.task1()
                elif task == "2":
                    tasks.T0412.task2(int(input()))
                elif task == "3":
                    tasks.T0412.task3(datetime.strptime(input("Введите дату(ДД.ММ.ГГГГ): "), "%d.%m.%Y").date())
                elif task == "4":
                    tasks.T0412.task4(datetime.strptime(input("Введите дату(ДД.ММ.ГГГГ): "), "%d.%m.%Y").date(), datetime.strptime(input("Введите дату(ДД.ММ.ГГГГ): "), "%d.%m.%Y").date())
                elif task == "5":
                    tasks.T0412.task5(datetime.strptime(input("Введите дату(ДД.ММ.ГГГГ): "), "%d.%m.%Y").date())
                else:
                    print("Некорректный ввод")

    def H0712(day):
            while True:
                print("______________________________________________________", f"Выбрана дата: {day}", sep="\n")
                task = input("Введите номер задания(1, 0 для возвращения): ")
                if task == "0":
                    print("Возвращение к выбору даты...")
                    break
                elif task == "1":
                    tasks.T0712.task1()
                else:
                    print("Некорректный ввод")

    def H0812(day):
            while True:
                print("______________________________________________________", f"Выбрана дата: {day}", sep="\n")
                task = input("Введите номер задания(1, 0 для возвращения): ")
                if task == "0":
                    print("Возвращение к выбору даты...")
                    break
                elif task == "1":
                    tasks.T0812.task1()
                else:
                    print("Некорректный ввод")

    def H1012(day):
            while True:
                print("______________________________________________________", f"Выбрана дата: {day}", sep="\n")
                task = input("Введите номер задания(1, 0 для возвращения): ")
                if task == "0":
                    print("Возвращение к выбору даты...")
                    break
                elif task == "1":
                    tasks.T1012.task1()
                else:
                    print("Некорректный ввод")
