def outer_function(param):
    def inner_function():
        print('Вложенная функция имеет доступ к <{}>'.format(param))
    return inner_function  # Возвращаем ссылку на функцию

x = outer_function('Some_Parameter')  # В x теперь хранится ссылка на объект-функцию
x()  # Вызываем её
# Вложенная функция имеет доступ к <Some_Parameter>

# Замыкание
def outer_function(param):
    def inner_function():
        print('Вложенная функция имеет доступ к <{}>'.format(param))
    return inner_function

x1 = outer_function('Some_Parameter_1')
x2 = outer_function('Some_Parameter_2')
x1()
x2()
# Вложенная функция имеет доступ к <Some_Parameter_1>
# Вложенная функция имеет доступ к <Some_Parameter_2>

# В таком случае в пространстве имен создается два независимых пространства, 
# не связанных между собой, чтобы не возникало путаницы при передаче разных
# аргументов.

# Инкапсуляция
# Так вот, принцип замыкания помогает инкапсулировать данные, даже не прибегая
# к парадигме ООП.

# Рассмотрим пример:

def make_account(balance):
    def deposit(amount):
        nonlocal balance
        balance += amount
        return balance

    def withdraw(amount):
        nonlocal balance
        if amount > balance:
            return "Insufficient funds"
        balance -= amount
        return balance

    return deposit, withdraw

deposit, withdraw = make_account(100)
print(deposit(15))
# 115
print(withdraw(30))
# 85
# В этом примере мы создаем банковский счет с начальным балансом. deposit 
# и withdraw — вложенные функции, которые имеют доступ к переменной balance.
# Когда мы вызываем функцию make_account, она возвращает два замыкания: 
# deposit и withdraw, которые мы затем можем использовать для внесения
# депозита и снятия средств.

# Заметьте, что баланс банковского счета инкапсулирован внутри замыканий 
# deposit и withdraw. Он не доступен извне и не может быть изменен напрямую.
# Изменить его можно только через замыкания deposit и withdraw, что 
# представляет собой некоторую форму инкапсуляции.

def make_multiplier_of(n):
    def multiplier(x):
        return x * n
    return multiplier
 
times3 = make_multiplier_of(3)
times5 = make_multiplier_of(5)
 
print(times3(times5(2)))

# Представьте: вы работаете в компании, которая разрабатывает мобильные приложения.
# Вы приступаете к тестированию функционала, который отслеживает, сколько раз
# пользователи выполняют определенные действия в приложении. Вам нужно создать
# замыкание-счетчик, которое поможет вам в этой задаче.
# Для этого создайте функцию create_counter, которая возвращает замыкание-счетчик.
# Счетчик должен увеличиваться на 1 каждый раз, когда вызывается замыкание.

# Пример работы программы:

def create_counter():
    count = 0
    def counter():
        nonlocal count
        count += 1
        return count
    return counter
counter = create_counter()
print(counter())  # вернет "1"
print(counter())  # вернет "2"
print(counter())  # вернет "3"

# 1
# 2
# 3

# Вы сотрудник финансовой компании, работающей над созданием системы, 
# отслеживающей транзакции пользователей. Вы заметили, что система должна
# уметь проверять уникальность идентификаторов транзакций.
# Задача – Вам нужно создать замыкание, которое будет проверять, встречалось
# ли значение ранее или нет.
# Вам необходимо проверять уникальность элементов. Создайте замыкание — функцию
# create_unique_checker, — которое принимает значение и возвращает True, 
# если это значение ранее не встречалось, и False в противном случае. 
# Подсказка: вспомните о структуре (типе данных) set.

# Пример работы программы:

def create_unique_checker():
    id = set()
    def checker(numb):
        if numb in id:
            return False
        else:
            id.add(numb)
            return True
    return checker
unique_checker = create_unique_checker()
print(unique_checker(5))  
print(unique_checker(5))  
print(unique_checker(10))  

# True
# False
# True

# Вы работаете в стартапе, который разрабатывает решения в области IoT. 
# Одна из ваших задач — определить эффективность выполнения различных функций 
# и модулей. Вам поступила задача создать функцию timer, которую будут использовать 
# в качестве таймера для измерения времени выполнения различных операций.
# Задача – Для этого вам необходимо создать замыкание, которое будет выступать
# в роли таймера. Это замыкание должно возвращать время, прошедшее с момента
# его последнего вызова.

# Пример работы программы:

import time
def timer():
    start = time.time()
    def stop_time():
        nonlocal start
        end = time.time()
        different = end - start
        return different
    return stop_time
my_timer = timer()
print(int(my_timer())) # int — для приближенного значения секунд
# Ждем немного...
time.sleep(2)
print(int(my_timer()))

# Вывод:
# 0
# 2

# Вы работаете в компании, разрабатывающей системы безопасности.
# Ваша задача — протестировать модули, которые отвечают за генерацию паролей
# для пользователей. Вам нужно создать замыкание, которое будет генерировать
# уникальные пароли заданной длины из заданных символов, чтобы убедиться в 
# его эффективности и безопасности.
# Создайте замыкание create_password_generator, которое будет генерировать
# пароль указанной длины из заданных символов. При каждом вызове должен
# генерироваться новый уникальный пароль.
# create_password_generator принимает целое число — длину генерируемого пароля,
# и symbols — строку из символов, которые будут участвовать в генерации пароля.
# Примечание: в качестве отправки ответа на проверку нужно только объявить 
# 'create_password_generator'.

# Пример работы программы:

import random
def create_password_generator(n, symbols):
    password = set()
    def create_password():
        nonlocal password
        for elem in range(n):
            index_ = random.randint(0, len(symbols)-1)
            password.add(symbols[index_])
        return password
    return create_password
symbols_for_password = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ\
0123456789'
password_generator = create_password_generator(10, symbols_for_password)
print(''.join(password_generator()))
password_generator = create_password_generator(10, symbols_for_password)
print(''.join(password_generator()))



# Stl0tgwWSL
# oboYrgROdF

import random  
  
# def create_random_set(length):  
#     # Создаем пустое множество  
#     random_set = set()  
      
#     # Заполняем множество случайными числами  
#     while len(random_set) < length:  
#         # Добавляем случайное число от 1 до 1000  
#         random_set.add(random.randint(1, 1000))  
          
#     return random_set 

import random

def create_password_generator(length, symbols):
    used_passwords = set()

    def generator():
        nonlocal used_passwords
        while True:
            password = ''.join(random.choice(symbols) for _ in range(length))
            if password not in used_passwords:
                used_passwords.add(password)
                return password

    return generator
symbols_for_password = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
password_generator = create_password_generator(10, symbols_for_password)
print(password_generator())
print(password_generator())

# Stl0tgwWSL
# oboYrgROdF


