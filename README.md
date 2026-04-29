# Redis Python

Projeto de estudo para integração com Redis utilizando Python, demonstrando operações de cache com dados de clientes.

## Tecnologias

- Python 3
- Redis
- Docker

## Configuração

1. Crie o arquivo `.env` na raiz do projeto:

```env
HOST=localhost
PORT=6379
DB=0
```

2. Suba o Redis com Docker:

```bash
docker compose up -d
```

3. Instale as dependências:

```bash
pip install -r requirements.txt
```

## Uso

```bash
python run.py
```

O script conecta ao Redis, insere dados de um cliente em um hash e recupera informações via cache local.
