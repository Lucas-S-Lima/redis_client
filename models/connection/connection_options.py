import os
from dotenv import load_dotenv


load_dotenv()

connection_options = {
    "REDIS_HOST": os.getenv("HOST"),
    "REDIS_PORT": int(os.getenv("PORT")),
    "REDIS_DB": int(os.getenv("DB"))
}