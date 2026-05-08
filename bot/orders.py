from binance.exceptions import BinanceAPIException

from bot.client import get_client
from bot.logging_config import setup_logger

logger = setup_logger()

client = get_client()


def place_order(symbol, side, order_type, quantity, price=None):

    try:

        logger.info(
            f"Request -> Symbol:{symbol}, Side:{side}, "
            f"Type:{order_type}, Quantity:{quantity}, Price:{price}"
        )

        if order_type == "MARKET":

            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=order_type,
                quantity=quantity
            )

        else:

            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=order_type,
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

        logger.info(f"Response -> {order}")

        return order

    except BinanceAPIException as e:

        logger.error(f"Binance API Error: {e}")

        raise

    except Exception as e:

        logger.error(f"Unexpected Error: {e}")

        raise