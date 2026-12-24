# functions = функции. Восемь методов лабораторной №1


class Functions:  # class = класс; все методы статические
    # staticmethod = статический метод: вызывается без создания объекта

    @staticmethod
    def bubble_sort(numbers):
        """Метод: сортировка пузырьком (bubble sort)."""
        result = list(numbers)                  # result = результат (копия списка)
        for i in range(len(result)):            # range = диапазон, len = длина
            for j in range(len(result) - 1 - i):
                if result[j] > result[j + 1]:   # соседи стоят неправильно
                    result[j], result[j + 1] = result[j + 1], result[j]
        return result                           # return = вернуть

    @staticmethod
    def is_palindrome(text):
        """Метод: палиндром ли строка (без учёта регистра и знаков)."""
        letters = [c for c in text.lower() if c.isalnum()]  # isalnum = буква или цифра
        return letters == letters[::-1]         # [::-1] = задом наперёд

    @staticmethod
    def factorial(n):
        """Метод: факториал числа."""
        if n < 0:
            raise ValueError("число меньше нуля")  # raise = вызвать ошибку
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result

    @staticmethod
    def fibonacci(position):
        """Метод: число Фибоначчи на позиции (position), счёт с 0."""
        if position < 0:
            raise ValueError("позиция меньше нуля")
        previous, current = 0, 1                # предыдущее и текущее
        for _ in range(position):
            previous, current = current, previous + current
        return previous

    @staticmethod
    def find_substring(text, part):
        """Метод: позиция подстроки (part) в строке (text) или -1."""
        for i in range(len(text) - len(part) + 1):
            if text[i:i + len(part)] == part:
                return i
        return -1

    @staticmethod
    def is_prime(n):
        """Метод: простое (prime) ли число."""
        if n < 2:
            return False                        # False = ложь
        divisor = 2                             # divisor = делитель
        while divisor * divisor <= n:           # while = пока
            if n % divisor == 0:                # % = остаток от деления
                return False
            divisor += 1
        return True                             # True = истина

    @staticmethod
    def reverse_number(x):
        """Метод: цифры в обратном порядке (reverse)."""
        sign = -1 if x < 0 else 1               # sign = знак
        result = sign * int(str(abs(x))[::-1])  # abs = модуль, str = в строку
        if result < -2**31 or result > 2**31 - 1:   # границы 32-битного числа
            return 0
        return result

    @staticmethod
    def to_roman(x):
        """Метод: перевод в римскую (roman) запись, от 1 до 3999."""
        if x < 1 or x > 3999:
            raise ValueError("нужно число от 1 до 3999")
        table = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
                 (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
                 (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
        result = ""
        for value, symbol in table:             # value = значение, symbol = знак
            while x >= value:
                result += symbol
                x -= value
        return result
