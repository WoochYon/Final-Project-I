import config
from api_client import safe_request
from logger import get_logger

logger = get_logger("market_data")

def get_current_price(symbol: str) -> int:
    """Fetches the current price of a given symbol."""
    params = {
        "FID_COND_MRKT_DIV_CODE": "J",
        "FID_INPUT_ISCD": symbol
    }
    data = safe_request("GET", config.EP_PRICE, config.TR_ID_PRICE, params=params)
    
    try:
        price = int(data["output"]["stck_prpr"])
        logger.info(f"Current price for {symbol}: {price:,} KRW")
        return price
    except (KeyError, TypeError) as e:
        logger.error("Failed to parse current price.")
        return 0
