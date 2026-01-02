# Домашнее задание №1.
# Создал отдельные переменные на каждый отдельный день.
day_1 = int(input('Введите свой расход на первый день: '))
day_2 = int(input('Введите свой расход на второй день: '))
day_3 = int(input('Введите свой расход на третий день: '))
day_4 = int(input('Введите свой расход на четвертый день: '))
day_5 = int(input('Введите свой расход на пятый день: '))
day_6 = int(input('Введите свой расход на шестой день: '))
day_7 = int(input('Введите свой расход на седьмой день: '))
# Создал переменную для недели.
number_of_days = 7
# Создал отдельную переменную и суммировал их туда.
sum_consumption = day_1 + day_2 + day_3 + day_4 + day_5 + day_6 + day_7
# Создал переменную которая будет выводит средний расход в день.
average_consumption = round(sum_consumption / number_of_days)

print(f'Общаясумма расходов: {sum_consumption}')
print(f'Средний расход в день: {average_consumption}')


# Домашка узнать из за чего не работала команда на эфире
# Как вы сами говорили что input выводит данные как строка str
# Я дал переменному age какой он тип данных это int теперь функция input не будет выводит как строка.

#name = input('What is your name? ').title()
#surname = "Рыскулбеков"
#age = int(input(f'name: {name} , please enter your age:'))
#height = 1.70
#current_year = 2026
#born = current_year - age
#print(f'name: {name} surname: {surname} born :{born}')




