my_dict = {
    'tuple': (1, 2, 3, 4, 5),
    'list': [1, 'one', 3.0, False, [1, 2, 3, 4, 5]],
    'dict': {'1': 'Python', '2': 'Java', '3': 'C#', '4': 'C++', '5': 'Golang'},
    'set': {1, 2, 'text', 'True', False}
}

# Вывод последнего элемента 'tuple'
print(my_dict['tuple'][-1])
# Удаление элемента под индексом 1 из 'list' и его запись в переменную
# Добавление элемента в конец списка
value = my_dict['list'].pop(1)
my_dict['list'].append(value)
# Добавление нового элемента в словарь 'dict'
# Удаление элемента из словаря
my_dict['dict'][('i am a tuple',)] = 'NewVALUE'
del my_dict['dict']['5']
# Добавление нового элемента ко множеству 'set'
# Удаление элемента из множества
my_dict['set'].add('newvalue')
my_dict['set'].discard('True')

print(my_dict)
