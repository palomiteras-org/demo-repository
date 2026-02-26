import logging

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")


def hello_world():
    logger.info("Hello, World!")


if __name__ == "__main__":
    hello_world()
