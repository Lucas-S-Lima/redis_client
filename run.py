from datetime import datetime
from models.connection import redis_connection, redis_commands
from configs.start_form import start_info

# Conexão com o Redis 
redis_conn = redis_connection.RedisConnectionHandler().connect()
redis_commands = redis_commands.RedisCommands(redis_conn)

# Inserção de dados no Redis
currently_date = datetime.now().strftime("%Y-%m-%d - %H:%M")
cliente_id = "cliente:1010"

redis_commands.insert_hash(cliente_id, "nome", "Lucas Lima")
redis_commands.insert_hash(cliente_id, "plano", "Premium")
redis_commands.insert_hash(cliente_id, "total_pedidos", "87")
redis_commands.insert_hash(cliente_id, "ticket_medio", "R$ 312.50")
redis_commands.insert_hash(cliente_id, "ultima_compra", currently_date)
redis_commands.insert_hash(cliente_id, "status", "ativo")

hash_itens = redis_commands.hgetall(cliente_id)

hash_dict = {}

for key, value in hash_itens.items():
    hash_dict[key.decode('utf-8')] = value.decode('utf-8')


# Carregando os dados do hash para o cache
cache = start_info.load_info(hash_dict)

cache1_value = start_info.get_info("ticket_medio")
print(f"Ticket médio do cliente: {cache1_value}")


