import logging
from src.logger import get_logger

def test_logger_writes_to_test_log(tmp_path):
    log_path = tmp_path / "test.log"
    logger = get_logger("isolated_test_logger", str(log_path))
    logger.info("test event")
    for handler in logger.handlers:
        handler.flush()
    assert log_path.exists()
    assert "test event" in log_path.read_text()
