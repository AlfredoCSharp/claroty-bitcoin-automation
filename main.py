from bl.btc_service import BTCService


def main():
    service = BTCService()
    record = service.collect_single_record()
    service.save_record(record)
    print(record)


if __name__ == "__main__":
    main()