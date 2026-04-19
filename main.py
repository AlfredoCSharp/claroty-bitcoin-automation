print("main started")

from bl.btc_service import BTCService


def main():
    print("inside main")
    service = BTCService()
    price = service.fetch_current_price()
    print(f"Current BTC price: {price} USD")


if __name__ == "__main__":
    main()