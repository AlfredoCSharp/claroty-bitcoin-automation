import time
from datetime import datetime, timedelta

from bl.btc_service import BTCService
from utils.graph import GraphGenerator


def run_collection(duration_minutes: int = 60, interval_seconds: int = 60):
    service = BTCService()
    end_time = datetime.now() + timedelta(minutes=duration_minutes)

    while datetime.now() < end_time:
        record = service.collect_single_record()
        service.save_record(record)
        print(record)
        time.sleep(interval_seconds)


def main():
    run_collection(duration_minutes=1, interval_seconds=5)

    graph_generator = GraphGenerator()
    graph_path = graph_generator.generate_graph()
    print(f"Graph saved to: {graph_path}")


if __name__ == "__main__":
    main()