APPROVED_CARD = {
    'number': '4444 4444 4444 4441',
    'month': '12',
    'year': '27',
    'owner': 'EFREMOVA',
    'cvc': '222'
}

DECLINED_CARD = {
    'number': '4444 4444 4444 4442',
    'month': '12',
    'year': '27',
    'owner': 'EFREMOVA',
    'cvc': '222'
}

INVALID_CARD_NUM = {'number': '0000 0000 0000 0000', 'month': '12', 'year': '27', 'owner': 'EFREMOVA', 'cvc': '222'}

INVALID_MONTH = {'number': '4444 4444 4444 4441', 'month': '13', 'year': '27', 'owner': 'EFREMOVA', 'cvc': '222'}

EXPIRED_CARD = {'number': '4444 4444 4444 4441', 'month': '12', 'year': '25', 'owner': 'EFREMOVA', 'cvc': '222'}

INVALID_YEAR = {'number': '4444 4444 4444 4441', 'month': '12', 'year': '32', 'owner': 'EFREMOVA', 'cvc': '222'}

CYRILLIC_NAME = {'number': '4444 4444 4444 4441', 'month': '12', 'year': '27', 'owner': 'ЕФРЕМОВА', 'cvc': '222'}

NUM_NAME = {'number': '4444 4444 4444 4441', 'month': '12', 'year': '27', 'owner': 'EFREM0VA', 'cvc': '222'}
