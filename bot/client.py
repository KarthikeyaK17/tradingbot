import os
from dotenv import load_dotenv
from binance.client import Client
import logging

log = logging.getLogger("bot")

def get_client() -> Client:
    load_dotenv()
    
    key = os.getenv("BINANCE_API_KEY")
    secret = os.getenv("BINANCE_API_SECRET")

    if not key or not secret:
        log.error("api keys missing")
        raise ValueError("BINANCE_API_KEY and BINANCE_API_SECRET needed in .env")

    return Client(api_key=key, api_secret=secret, testnet=True)
