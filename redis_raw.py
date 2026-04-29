""" Comandos Básicos do Redis """

# Conexão com o Redis

import redis
r = redis.Redis(host='localhost', port=6379, db=0)

# Chave-Valor
r.set('chave_teste', 'valor_teste')
value = r.get('chave_teste').decode('utf-8')
print(type(value), value)

# Deleção de chaves
r.delete('chave_teste')

# Hash

r.hset('hash_teste', 'nome', 'José')
r.hset('hash_teste', 'idade', 40)
r.hset('hash_teste', 'cidade', 'São Caetano do Sul')

#Busca nos hashes
nome = r.hget('hash_teste', 'nome').decode('utf-8')
idade = r.hget('hash_teste', 'idade').decode('utf-8')
cidade = r.hget('hash_teste', 'cidade').decode('utf-8')
print(type(nome), nome)
print(type(idade), idade)
print(type(cidade), cidade)

# Deleção nos hashes
r.hdel('hash_teste', 'nome')

# Verificando a existência de chaves
has_key = r.exists('chave_teste')
has_hash = r.exists('hash_teste')
has_hash_field = r.hexists('hash_teste', 'idade')






