def format_time(hour, minute, separator=":"): #делаем красивое время с разделителем
    if hour <0 or hour > 23 or minute < 0 or minute > 59:
        return "Ошибка времени" #если часы или минуты неправильные
    if hour < 10:
        h_str = "0" + str(hour) #добавляем нолик спереди если цифра одна
    else: h_str = str(hour)
    if minute < 10:
        m_str = "0" + str(minute) #так же добавляем нолик к минутам
    else: 
        m_str = str(minute)
    return h_str + separator + m_str #склеиваем часы разделитель и минуты
def lesson_label(subject, hour, minute): #собираем строку с предметом и временем
    time_str = format_time(hour, minute) #берем готовое время из первой функции
    if time_str == "Ошибка времени":
        return "Ошибка времени" #если время неверное предмет не пишем
    else:
        return subject + " - " + time_str

print(format_time(9, 5)) #проверяем работу функций
print(format_time(14, 30, separator="."))
print(lesson_label("Информатика", 8, 15))
print(lesson_label("Математика", 25, 10))
