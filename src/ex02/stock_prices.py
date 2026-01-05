import sys


def get_stock_price(company_name: str):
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

    company_key = None
    for name in companies:
        if name.lower() == company_name.lower():
            company_key = name
            break

    if company_key is None:
        print("Unknown company.")
        return

    ticker = companies[company_key]
    print(stocks[ticker])


def main():
    if len(sys.argv) != 2:
        return
    get_stock_price(sys.argv[1])


if __name__ == '__main__':
    main()
