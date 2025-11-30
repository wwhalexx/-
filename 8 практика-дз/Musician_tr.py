from Musician import Musician, Soloist

m = Musician('Колянчик', 'гитара', 3)
s = Soloist('Васька', 'скрипка', 5)

m.practice(2)     
s.practice(2)     

print(m)          
print('Инициал инструмента музыканта:', m.get_instrument_initial())

print(s)
print('Инициал инструмента солиста:', s.get_instrument_initial())
