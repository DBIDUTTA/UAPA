import logging

logger = logging.getLogger(__name__)


def handle_node_error(node_name: str, error: Exception):
    logger.exception("%s failed: %s", node_name, error)