class DatabasePool:

    _databases = []         
    DB_LIMIT = 4

    def __new__(cls, *args, **kwargs):
        if len(cls._databases) >= cls.DB_LIMIT:
            raise RuntimeError("Базы данных: лимит превышен!")
        obj = super().__new__(cls)
        obj._pool_id = id(obj)          
        cls._databases.append(obj._pool_id)
        return obj
    
    def __init__(self, db_name: str):
        self.name = db_name

    def __del__(self):
        cls = type(self)
        if hasattr(self, "_pool_id") and hasattr(cls, "_databases"):
            try:
                cls._databases.remove(self._pool_id)
            except ValueError:
                pass

