import logging
from logging.handlers import RotatingFileHandler

def setup_log():
    log = logging.getLogger("bot")
    if log.hasHandlers():
        return log
        
    log.setLevel(logging.INFO)
    fmt = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s", "%Y-%m-%d %H:%M:%S")
    
    fh = RotatingFileHandler("trading_bot.log", maxBytes=1024*1024, backupCount=2)
    fh.setFormatter(fmt)
    log.addHandler(fh)
    
    return log

log = setup_log()
