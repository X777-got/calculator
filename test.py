class NegativeNumberError(Exception):
    pass

def square_root(x):
    if x < 0:
        raise NegativeNumberError("Ошибка: корень из отрицательного числа не определен")
    return x** 0.5

try:
    num = int(input())
    result = square_root(num)
    print(result)

except NegativeNumberError as e:
    print(e)
except ValueError:
    print("Ошибка: введено не число")





try:
    a = 10
    b = 4
    result = a / b
except TypeError:
    print("Ошибка: введено не число")
except ZeroDivisionError:
    print ("Ошибка: деление на 0 невозможно")
else:
    print (f"результат: {result}")
finally:
    print("Программа завершена")