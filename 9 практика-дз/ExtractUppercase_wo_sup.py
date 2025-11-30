class ExtractUppercase:
    def __init__(self, text: str):
        print('старт ExtractUppercase инит')
        self.text = text
        self.upper_letters = [i for i in text if i.isupper()]
        print('конец ExtractUppercase инит')

class UppercaseCounter(ExtractUppercase):
    def __init__(self, text):
        print('старт UppercaseCounter инит')
        ExtractUppercase.__init__(self, text)
        self.upper_count = len(self.upper_letters)
        print('конец UppercaseCounter инит')

class UniqueUppercaseFinder(ExtractUppercase):
    def __init__(self, text):
        print('старт UniqueUppercaseFinder инит')
        ExtractUppercase.__init__(self, text)
        self.unique_uppers = set(self.upper_letters)
        print('конец UppercaseCounter инит')

class UppercaseAnalyzer(UppercaseCounter, UniqueUppercaseFinder):
    def __init__(self, text):
        UppercaseCounter.__init__(self, text)
        UniqueUppercaseFinder.__init__(self, text)
        print(f'Кол-во заглавных букв: {self.upper_count}, уникальные: {self.unique_uppers}')

a = UppercaseAnalyzer('ЕЕЕЕлки ИгоЛки')
print(a.upper_letters)