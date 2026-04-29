from redis import Redis

class RedisCommands:

    def __init__(self, redis_conn: Redis) -> None:
        self.__redis_conn = redis_conn

    def insert(self, key: str, value: any) -> None:
        self.__redis_conn.set(key, value)

    def get(self, key: str) -> any:
        value = self.__redis_conn.get(key)
        
        if value is not None:
            return value.decode('utf-8')
        return None
    
    def insert_hash(self, hash_name: str, field: str, value: any) -> any:
        self.__redis_conn.hset(hash_name, field, value)

    def get_hash(self, hash_name: str, field: str) -> any:
        value = self.__redis_conn.hget(hash_name, field)
        
        if value is not None:
            return value.decode('utf-8')
        return None
    
    def insert_ex(self, key: str, value: any, ex: int) -> None:
        self.__redis_conn.set(key, value, ex=ex)

    def insert_hash_ex(self, hash_name: str, field: str, value: any, ex: int) -> None:
        self.__redis_conn.hset(hash_name, field, value)
        self.__redis_conn.expire(hash_name, ex=ex)

    def delete(self, key: str) -> None:
        self.__redis_conn.delete(key)

    def delete_hash_field(self, hash_name: str, field: str) -> None:
        self.__redis_conn.hdel(hash_name, field)

    def exists(self, key: str) -> bool:
        return self.__redis_conn.exists(key) == 1   
    
    def hash_exists(self, hash_name: str, field: str) -> bool:
        return self.__redis_conn.hexists(hash_name, field) == 1
    
    def hgetall(self, hash_name: str) -> dict:
        return self.__redis_conn.hgetall(hash_name)
    
    
        