from MessageQueue import MessageQueue

mq1 = MessageQueue("orders", 100, 30)
mq2 = MessageQueue("notifications", 50, 60)
print(mq1._max_messages == mq2._max_messages)
print(mq1.send("New order "))
print(mq2.clear())
print("Max messages: " , mq1._max_messages) 