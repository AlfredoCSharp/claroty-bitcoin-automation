import argparse
import time
from datetime import datetime, timedelta

from api.bitcoin_client import BTCClient
from bl.bitcoin_service import BTCService
from utils.graph import GraphGenerator
from utils.file_handler import FileHandler
from utils.email_sender import EmailSender


def run_collection(duration_minutes: int = 60, interval_seconds: int = 60):
    service = BTCService()
    end_time = datetime.now() + timedelta(minutes=duration_minutes)

    while datetime.now() < end_time:
        record = service.collect_single_record()
        service.save_record(record)
        print(record)
        time.sleep(interval_seconds)


def main():
    # TEST MODE
    run_collection(duration_minutes=1, interval_seconds=5)

    graph_generator = GraphGenerator()
    graph_path = graph_generator.generate_graph()

    file_handler = FileHandler()
    max_price = file_handler.get_max_price()

    email_sender = EmailSender()
    email_sender.send_email(
        subject="BTC Price Report",
        body=f"Maximum BTC price in the last run: {max_price} USD",
        attachment_path=graph_path
    )

    print(f"Graph saved to: {graph_path}")
    print(f"Max price: {max_price}")


if __name__ == "__main__":
    main()