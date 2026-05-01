from binance.exceptions import BinanceAPIException, BinanceRequestException
from bot.client import get_binance_client
from bot.logging_config import logger

def place_order(symbol: str, side: str, order_type: str, quantity: float, price: float = None):
    """
    Places an order on Binance Futures Testnet.
    """
    client = get_binance_client()
    
    order_params = {
        'symbol': symbol,
        'side': side,
        'type': order_type,
        'quantity': quantity
    }
    
    if order_type == 'LIMIT':
        order_params['price'] = price
        order_params['timeInForce'] = 'GTC'  # Good Till Cancelled
        
    logger.info(f"Initiating order request: {order_params}")
    
    try:
        response = client.futures_create_order(**order_params)
        logger.info(f"Order successful. Response: {response}")
        return response
    except BinanceAPIException as e:
        logger.error(f"Binance API Exception: {e.status_code} - {e.message}")
        raise
    except BinanceRequestException as e:
        logger.error(f"Binance Request Exception (Network issue): {e}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        raise
