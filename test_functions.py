# Модульные тесты (test = тест)
import pytest                                   # библиотека для тестов

from functions import Functions as F            # берём наш класс


# parametrize = запустить один тест с разными данными
# expected = ожидаемый результат; assert = проверить, что верно
@pytest.mark.parametrize("data, expected", [
    ([3, 1, 2], [1, 2, 3]), ([], []), ([5], [5]), ([2, -1, 2], [-1, 2, 2])])
def test_bubble_sort(data, expected):
    assert F.bubble_sort(data) == expected


@pytest.mark.parametrize("text, expected", [
    ("шалаш", True), ("А роза упала на лапу Азора", True),
    ("привет", False), ("", True)])
def test_is_palindrome(text, expected):
    assert F.is_palindrome(text) == expected


@pytest.mark.parametrize("n, expected", [(0, 1), (1, 1), (5, 120), (10, 3628800)])
def test_factorial(n, expected):
    assert F.factorial(n) == expected


@pytest.mark.parametrize("n, expected", [(0, 0), (1, 1), (2, 1), (10, 55)])
def test_fibonacci(n, expected):
    assert F.fibonacci(n) == expected


@pytest.mark.parametrize("text, part, expected", [
    ("abcde", "cd", 2), ("abc", "a", 0), ("abc", "z", -1), ("ab", "abc", -1)])
def test_find_substring(text, part, expected):
    assert F.find_substring(text, part) == expected


@pytest.mark.parametrize("n, expected", [
    (2, True), (13, True), (9, False), (1, False), (-7, False)])
def test_is_prime(n, expected):
    assert F.is_prime(n) == expected


@pytest.mark.parametrize("x, expected", [
    (123, 321), (-120, -21), (0, 0), (1534236469, 0)])
def test_reverse_number(x, expected):
    assert F.reverse_number(x) == expected


@pytest.mark.parametrize("x, expected", [
    (1, "I"), (4, "IV"), (2026, "MMXXVI"), (3999, "MMMCMXCIX")])
def test_to_roman(x, expected):
    assert F.to_roman(x) == expected


# Проверка ошибок: raises = должна возникнуть ошибка
@pytest.mark.parametrize("method, value", [
    (F.factorial, -1), (F.fibonacci, -1), (F.to_roman, 0), (F.to_roman, 4000)])
def test_errors(method, value):
    with pytest.raises(ValueError):
        method(value)
