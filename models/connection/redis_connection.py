from redis import Redis
from models.connection.connection_options import connection_options


class RedisConnectionHandler:
    def __init__(self) -> None:
        self.__host = connection_options["REDIS_HOST"]
        self.__port = connection_options["REDIS_PORT"]
        self.__db = connection_options["REDIS_DB"]
        self.__connection = None

    def connect(self) -> Redis:
        self.__connection = Redis(
            host=self.__host,
            port=self.__port,
            db=self.__db
        )
        return self.__connection
    
    def get_connection(self) -> Redis:
        return self.__connection
    
    