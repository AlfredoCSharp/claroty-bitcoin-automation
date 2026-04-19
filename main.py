import time
from datetime import datetime, timedelta

from bl.btc_service import BTCService


def run_collection(duration_minutes: int = 60, interval_seconds: int = 60):
    service = BTCService()
    end_time = datetime.now() + timedelta(minutes=duration_minutes)

    while datetime.now() < end_time:
        record = service.collect_single_record()
        service.save_record(record)
        print(record)
        time.sleep(interval_seconds)


def main():
    # TEST MODE (fast run)
    run_collection(duration_minutes=1, interval_seconds=5)

    # REAL MODE (uncomment before submission)
    # run_collection(duration_minutes=60, interval_seconds=60)


if __name__ == "__main__":
    main()