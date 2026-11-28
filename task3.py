def make_counter(start=0, step=1): #создаем счетчик с начальным значением и шагом
    def next_value(): #функция внутри функции для счета
        nonlocal start #берем переменную start из внешней функции
        start = start + step #прибавляем шаг к текущему значению
        return start
    return next_value #возвращаем саму функцию без скобок

a = make_counter() #создаем первый счетчик по умолчанию
print(a())
print(a())
print(a())

b = make_counter(start=10, step=5) #создаем второй независимый счетчик
print(b())
print(b())

print(a()) #проверяем что первый счетчик не сбился
