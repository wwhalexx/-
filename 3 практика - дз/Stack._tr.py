from Stack import Stack

stack = Stack ( push_limit_per_call =3)
added = stack.push (1 , 2 , 3 , 4, 5) # добавит 1 ,2 ,3; вернет 3
print ("Добавлено :" , added )
added = stack.push (6 , 7) # добавит 6 ,7; вернет 2
print ("Добавлено :" , added )
print ("Размер стека: " , stack.size () )
print ("Верхний элемент:" , stack . peek () )
popped = stack.pop ()
print ("Вытолкнут :" , popped ) # 7
print ("Размер после pop :" , stack.size () )
print ("Верхний элемент:" , stack.peek () ) # 6