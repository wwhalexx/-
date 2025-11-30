import unittest

def compare_three_numbers(a, b, c):
    if not all(isinstance(x, (int, float)) for x in (a, b, c)):
        raise TypeError("All arguments must be numbers")

    if a == b == c:
        return 'all equal'
    if a != b and a != c and b != c:
        return 'all different'
    return 'two equal'


class TestCompareThreeNumbers(unittest.TestCase):
    def test_all_equal(self):
        self.assertEqual(compare_three_numbers(5, 5, 5), 'all equal') # Все три числа равны

    def test_all_different(self):
        self.assertEqual(compare_three_numbers(1, 2, 3), 'all different') # Все три числа разные

    def test_two_equal_first_second(self):
        self.assertEqual(compare_three_numbers(7, 7, 9), 'two equal') # Равны первые два числа

    def test_two_equal_first_third(self):
        self.assertEqual(compare_three_numbers(8, 3, 8), 'two equal') # Равны первое и третье числа

    def test_two_equal_second_third(self):
        self.assertEqual(compare_three_numbers(4, 6, 6), 'two equal') # Равны второе и третье числа

    def test_negative_numbers(self):
        self.assertEqual(compare_three_numbers(-1, -2, -3), 'all different') # Отрицательные числа

    def test_floats(self):
        self.assertEqual(compare_three_numbers(1.5, 1.5, 2.0), 'two equal') # Работа с числами с плавающей точкой

    def test_mix_int_and_float_equal(self):
        self.assertEqual(compare_three_numbers(2, 2.0, 2), 'all equal') # Смешанные типы int и float, но равные значения

    def test_mix_int_and_float_different(self):
        self.assertEqual(compare_three_numbers(1, 2.0, 3), 'all different') # Смешанные типы int и float, но разные значения

    # Ошибки
    def test_invalid_type_string(self):
        with self.assertRaises(TypeError):
            compare_three_numbers(1, "2", 3) # Ошибка при передаче строки

    def test_invalid_type_none(self):
        with self.assertRaises(TypeError):
            compare_three_numbers(1, None, 3) # Ошибка при передаче None

    def test_invalid_type_list(self):
        with self.assertRaises(TypeError):
            compare_three_numbers([1], 2, 3) # Ошибка при передаче списка
        

if __name__ == '__main__':
    unittest.main(verbosity=2)
