import sys


def show_company_and_price(ticker: str):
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

    ticker = ticker.upper()

    company_name = None
    for company, symbol in companies.items():
        if symbol == ticker:
            company_name = company
            break

    if company_name is None:
        print("Unknown ticker")
        return

    print(company_name, stocks[ticker])


def main():
    if len(sys.argv) != 2:
        return
    show_company_and_price(sys.argv[1])


if __name__ == '__main__':
    main()
