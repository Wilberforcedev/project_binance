import requests
from antrade.config_binance import CLIENT
from telegram.config_telegram import CHAT_ID, TELETOKEN

symbol_list = [
    'BTCUSDT', 'ETHUSDT', 'BNBUSDT', 'XRPUSDT', 'DOTUSDT', 'LINKUSDT',
    'ADAUSDT', 'SOLUSDT', 'MATICUSDT', 'UNIUSDT', 'NEARUSDT', 'AVAXUSDT'
]


def round_float(num: float) -> int:
    """ Расчет количества знаков после запятой у числа типа float 
    """
    num_str = str(num)
    counter = 0
    for i in num_str[::-1]:
        if i == '.':
            break
        else:
            counter += 1
    return counter


def get_balance_ticker(ticker) -> float:
    """ Получение баланса спотового кошелька Binance
    """
    asset_balance = CLIENT.get_asset_balance(ticker)
    if ticker == 'USDT':
        round_balance = 1
    else:
        round_balance = 4
    balance_free = round(float(asset_balance.get('free')), round_balance)
    return balance_free


def send_message(message) -> bool:
    """Send a Telegram notification without interrupting completed trading work."""
    try:
        response = requests.post(
            f'https://api.telegram.org/bot{TELETOKEN}/sendMessage',
            json={'chat_id': CHAT_ID, 'text': message},
            timeout=(3.05, 10),
        )
        response.raise_for_status()
    except requests.RequestException as error:
        # Do not expose the bot token or message contents in logs.
        print(f'Telegram notification failed: {error.__class__.__name__}')
        return False
    return True
