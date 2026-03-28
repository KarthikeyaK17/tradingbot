import streamlit as st
import os
from bot.client import get_client
from bot.validators import Side, Type, check_qty, check_price, check_stop_price
from bot.orders import place_order

st.set_page_config(page_title="Binance Futures Bot", page_icon="🤖", layout="centered")

st.title("🤖 Binance Futures Dashboard")
st.markdown("Trade directly on the **Testnet** using this lightweight web interface!")

st.header("Place Order")

with st.form("order_form"):
    col1, col2 = st.columns(2)
    with col1:
        symbol = st.text_input("Symbol (e.g. BTCUSDT)", "BTCUSDT").upper()
        side_val = st.selectbox("Order Side", [s.value for s in Side])
    with col2:
        type_val = st.selectbox("Order Type", [t.value for t in Type])
        qty = st.number_input("Quantity", min_value=0.001, value=0.01, step=0.01, format="%.3f")
        
    st.write("---")
    res_col1, res_col2 = st.columns(2)
    with res_col1:
        price = st.number_input("Limit Price (Required for LIMIT/STOP)", min_value=0.0, value=0.0, step=10.0, format="%.2f")
    with res_col2:
        stop_price = st.number_input("Stop Price (Required for STOP)", min_value=0.0, value=0.0, step=10.0, format="%.2f")
        
    submitted = st.form_submit_button("🚀 Execute Order")
    
if submitted:
    try:
        side = Side(side_val)
        ord_type = Type(type_val)
        
        q = check_qty(qty)
        p = check_price(ord_type, price) if ord_type in [Type.LIMIT, Type.STOP] else None
        sp = check_stop_price(ord_type, stop_price) if ord_type == Type.STOP else None
        
        with st.spinner("Contacting Binance Testnet..."):
            client = get_client()
            res = place_order(client, symbol, side, ord_type, q, p, sp)
            
        st.success(f"✅ Order Placed Successfully! (ID: {res.get('orderId')})")
        with st.expander("View Full Response"):
            st.json(res)
            
    except ValueError as ve:
        st.error(f"Validation Error: {ve}")
    except Exception as e:
        st.error(f"API Error: {e}")
