import sys


def build_data():
    companies = {
        'Apple': 'AAPL',
        'Microsoft': 'MSFT',
        'Netflix': 'NFLX',
        'Tesla': 'TSLA',
        'Nokia': 'NOK'
    }

    stocks = {
        'AAPL': 287.73,
        'MSFT': 173.79,
        'NFLX': 416.90,
        'TSLA': 724.88,
        'NOK': 3.37
    }

    companies_lc = {name.lower(): ticker for name, ticker in companies.items()}
    ticker_to_company = {ticker: name for name, ticker in companies.items()}

    return companies_lc, ticker_to_company, stocks


def process_token(token: str, companies_lc, ticker_to_company, stocks):
    t = token.strip()
    if t == "":
        return None  # сигнал: ошибка формата (две запятые подряд или пустой элемент)

    t_upper = t.upper()
    t_lower = t.lower()

    # 1) Это тикер?
    if t_upper in stocks and t_upper in ticker_to_company:
        company = ticker_to_company[t_upper]
        return f"{t_upper} is a ticker symbol for {company}"

    # 2) Это компания?
    if t_lower in companies_lc:
        company = None
        # восстанавливаем красивое имя компании
        ticker = companies_lc[t_lower]
        company = ticker_to_company[ticker]
        price = stocks[ticker]
        return f"{company} stock price is {price}"

    # 3) Неизвестно
    return f"{t} is an unknown company or an unknown ticker symbol"


def main():
    if len(sys.argv) != 2:
        return

    companies_lc, ticker_to_company, stocks = build_data()

    parts = sys.argv[1].split(',')

    # если есть пустой элемент (после strip) — ничего не выводим
    cleaned = [p.strip() for p in parts]
    if any(p == "" for p in cleaned):
        return

    for token in cleaned:
        line = process_token(token, companies_lc, ticker_to_company, stocks)
        if line is None:
            return
        print(line)


if __name__ == '__main__':
    main()
