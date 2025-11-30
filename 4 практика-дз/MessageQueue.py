class MessageQueue:

    _queue = None

    def __new__(cls, *arga, **kwargs):
        if MessageQueue._queue is None:
            MessageQueue._queue = super().__new__(cls)
        return MessageQueue._queue
    
    def __init__(self, queue_name: str, max_messages: int, timeout: int):
        if not hasattr(self, "flag"):
            self._queue_name = queue_name
            self._max_messages = max_messages
            self._timeout = timeout

    def send(self, message:str):
        return f'Отправка сообщения "{message}" в очередь {self._queue_name}'
    
    def __del__(self):
        return 'Сообщение закрыто'
    
    def receive(self):
        return 'Сообщение получено'
    
    def clear(self):
        return 'Очередь очищена'
    


    


        