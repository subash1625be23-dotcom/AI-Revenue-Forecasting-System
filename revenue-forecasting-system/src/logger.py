import logging
from pathlib import Path

def get_logger(name="revenue_forecasting", log_file="logs/app.log"):
    logger = logging.getLogger(name)
    if not logger.handlers:
        Path(log_file).parent.mkdir(parents=True, exist_ok=True)
        logger.setLevel(logging.INFO)
        handler = logging.FileHandler(log_file)
        handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
        logger.addHandler(handler)
    return logger
