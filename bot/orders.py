from binance.client import Client
from .logging_config import log
from .validators import Side, Type

def place_order(client: Client, symbol: str, side: Side, type: Type, qty: float, price: float = None, stop_price: float = None):
    log.info(f"placing {type.value} {side.value} order for {qty} {symbol}")
    
    data = {
        "symbol": symbol.upper(),
        "side": side.value,
        "type": type.value,
        "quantity": qty
    }

    if type in [Type.LIMIT, Type.STOP]:
        data["price"] = price
        data["timeInForce"] = "GTC"
        
    if type == Type.STOP:
        data["stopPrice"] = stop_price

    try:
        res = client.futures_create_order(**data)
        log.info(f"order placed: {res.get('orderId')}")
        return res
    except Exception as e:
        log.error(f"order failed: {e}")
        raise
