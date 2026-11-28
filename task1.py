def count_by_letter(words, letter): #считаем слова на нужную букву
    if not words:
        return 0 #если список пустой то сразу ноль
    count = 0
    for word in words:
        first_bukva= word[0] #берем первую букву слова
        if first_bukva==letter.lower() or first_bukva == letter.upper(): #проверяем маленькую и большую букву
            count += 1
    return count

def longest_word(words): #ищем самое длинное слово
    if not words:
        return "" #для пустого списка возвращаем пустую строку
    longest = ""
    for word in words:
        if len(word)>len(longest): #сравниваем длину слов
            longest = word 
    return longest 

print (count_by_letter(["Море", "мост", "лес", "машина", "Маяк"],  "м")) #проверяем функции
print (count_by_letter([],  "м"))
print (longest_word(["Море", "мост", "лес", "машина", "Маяк"]))
print (longest_word([]))
print (count_by_letter(["кот", "дом", "сон"], "с"))
print (longest_word(["кот", "дом", "сон"]))




            

