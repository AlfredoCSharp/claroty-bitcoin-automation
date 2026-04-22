from __future__ import annotations

from datetime import datetime, timezone

import pytest

from models.btc_price_record import BTCPriceRecord
from utils.email_sender import EmailSender
from utils.file_handler import FileHandler
from utils.graph import GraphGenerator


@pytest.mark.integration
@pytest.mark.manual
@pytest.mark.timeout(20)
def test_email_sender_can_send_real_email_with_graph_attachment(temp_dir, email_configuration_present) -> None:
    if not email_configuration_present:
        pytest.skip("Real email integration requires EMAIL_SENDER, EMAIL_PASSWORD, EMAIL_RECEIVER, SMTP_SERVER, and SMTP_PORT.")

    json_path = temp_dir / "btc_prices.json"
    graph_path = temp_dir / "btc_graph.png"
    file_handler = FileHandler(output_file=json_path)
    file_handler.save_records(
        [
            BTCPriceRecord(timestamp=datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc), price_usd=50000.12),
            BTCPriceRecord(timestamp=datetime(2026, 4, 22, 10, 1, 0, tzinfo=timezone.utc), price_usd=50100.12),
        ]
    )
    graph_generator = GraphGenerator(input_file=json_path, output_file=graph_path, file_handler=file_handler)
    generated_graph_path = graph_generator.generate_graph()

    EmailSender().send_email(
        subject="Manual BTC Email Integration Test",
        body="This is a manual integration test email for the Bitcoin automation assignment.",
        attachment_path=generated_graph_path,
        summary_details={"Max BTC price": "$50,100.12"},
    )
