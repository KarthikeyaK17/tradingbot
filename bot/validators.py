from enum import Enum

class Side(str, Enum):
    BUY = "BUY"
    SELL = "SELL"

class Type(str, Enum):
    MARKET = "MARKET"
    LIMIT = "LIMIT"
    STOP = "STOP"

def check_qty(qty: float):
    if qty <= 0:
        raise ValueError("qty must be > 0")
    return qty

def check_price(order_type: Type, price: float):
    if order_type in [Type.LIMIT, Type.STOP]:
        if not price or price <= 0:
            raise ValueError(f"positive price needed for {order_type.value} orders")
    return price

def check_stop_price(order_type: Type, stop_price: float):
    if order_type == Type.STOP:
        if not stop_price or stop_price <= 0:
            raise ValueError("positive stop price needed for STOP orders")
    return stop_price
