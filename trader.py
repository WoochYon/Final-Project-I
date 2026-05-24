import time
from datetime import datetime
import config
from market_data import get_current_price
from account import get_holdings_and_balance
from orders import place_order
from logger import get_logger

logger = get_logger("trader")

def is_trading_window() -> bool:
    """Checks if current time is between 09:10 and 15:30."""
    now = datetime.now()
    start_time = now.replace(hour=9, minute=10, second=0, microsecond=0)
    end_time = now.replace(hour=15, minute=30, second=0, microsecond=0)
    return start_time <= now <= end_time

def run_trading_loop():
    logger.info("Initializing Trading Bot...")
    
    while True:
        now = datetime.now()
        
        # 1. Stop if trading day is over
        if now.hour >= 15 and now.minute > 30:
            logger.info("Trading window closed (after 15:30). Shutting down.")
            break
            
        # 2. Wait if before trading window
        if not is_trading_window():
            logger.info("Outside trading window. Waiting...")
            time.sleep(60)
            continue
            
        logger.info(f"--- Starting new trading cycle at {now.strftime('%H:%M:%S')} ---")
        
        # 3. Check current price
        price = get_current_price(config.SYMBOL)
        if price == 0:
            time.sleep(config.POLL_INTERVAL_SEC)
            continue
            
        # 4. Check initial balance/holdings
        initial_status = get_holdings_and_balance()
        
        # 5. Calculate target prices
        buy_price = price - config.ORDER_PRICE_SPREAD
        sell_price = price + config.ORDER_PRICE_SPREAD
        
        # 6. Execute Orders
        # Place Buy Order (if we have enough cash)
        if initial_status["cash"] >= buy_price * config.ORDER_QTY:
            place_order(config.SYMBOL, buy_price, config.ORDER_QTY, is_buy=True)
        else:
            logger.warning("Insufficient cash for buy order.")
            
        # Place Sell Order (if we have holdings)
        if initial_status["symbol_qty"] >= config.ORDER_QTY:
            place_order(config.SYMBOL, sell_price, config.ORDER_QTY, is_buy=False)
        else:
            logger.warning("Insufficient holdings for sell order.")
            
        # 7. Verify Execution
        # We wait slightly to allow mock exchange processing, then check balances again
        logger.info("Waiting 3 seconds before verifying execution...")
        time.sleep(3)
        final_status = get_holdings_and_balance()
        
        # Simple logging check to see if cash or holdings changed
        if initial_status != final_status:
            logger.info("Execution suspected! Holdings or balance changed.")
        else:
            logger.info("No immediate execution detected (orders likely sitting in book).")
            
        # 8. Sleep conservatively to avoid rate limit
        logger.info(f"Cycle complete. Sleeping for {config.POLL_INTERVAL_SEC} seconds to respect rate limits.")
        time.sleep(config.POLL_INTERVAL_SEC)
