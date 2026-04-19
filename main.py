import time

from bl.btc_service import BTCService


def main():
    service = BTCService()

    for _ in range(3):
        record = service.collect_single_record()
        service.save_record(record)
        print(record)
        time.sleep(5)


if __name__ == "__main__":
    main()