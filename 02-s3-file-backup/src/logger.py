import logging
from pathlib import Path


def setup_logger():
    log_directory = Path("logs")
    log_directory.mkdir(exist_ok=True)

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        handlers=[
            logging.FileHandler(log_directory / "backup.log"),
            logging.StreamHandler()
        ]
    )