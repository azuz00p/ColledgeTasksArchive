from hub import Hub


# Шаблон для расширения
"""
    elif day == "00.00":
        Hub.H0000(day)
"""

Hub.welcom()
while True:
    print("______________________________________________________")
    day = input("Введите дату урока(-ов)(дд.мм), 1 для отображения списка доступных дат, 0 для выключения: ")
    if day == "0":
        print("Завершение работы...")
        break

    if day == "1":
        Hub.days()

    elif day == "24.09":
        Hub.H2409(day)

    elif day == "25.09":
        Hub.H2509(day)

    elif day == "29.09":
        Hub.H2909(day)

    elif day == "02.10":
        Hub.H0210(day)

    elif day == "05.10":
        Hub.H0510(day)

    elif day == "12.10":
        Hub.H1210(day)

    elif day == "16.10":
        Hub.H1610(day)

    elif day == "19.10":
        Hub.H1910(day)

    elif day == "21.10":
        Hub.H2110(day)

    elif day == "23.10":
        Hub.H2310(day)

    elif day == "27.10":
        Hub.H2710(day)

    elif day == "28.10":
        Hub.H2810(day)

    elif day == "30.10":
        Hub.H3010(day)

    elif day == "02.11":
        Hub.H0211(day)

    elif day == "06.11":
        Hub.H0611(day)

    elif day == "16.11":
        Hub.H1611(day)

    elif day == "17.11":
        Hub.H1711(day)

    elif day == "19.11":
        Hub.H1911(day)

    elif day == "23.11":
        Hub.H2311(day)

    elif day == "24.11":
        Hub.H2411(day)

    elif day == "26.11":
        Hub.H2611(day)

    elif day == "30.11":
        Hub.H3011(day)

    elif day == "01.12":
        Hub.H0112(day)

    elif day == "03.12":
        Hub.H0312(day)

    elif day == "04.12":
        Hub.H0412(day)

    elif day == "07.12":
        Hub.H0712(day)

    elif day == "08.12":
        Hub.H0812(day)

    elif day == "10.12":
        Hub.H1012(day)

    else:
        print("Некорректный ввод")
