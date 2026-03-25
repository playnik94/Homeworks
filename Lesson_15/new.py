import logging
import dz


def main():
    """
    The main entry point of the application
    """

    logger = logging.getLogger("dz.app")
    logger.setLevel(logging.INFO)

    fh = logging.FileHandler("new_snake.log")

    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    fh.setFormatter(formatter)

    logger.addHandler(fh)

    logger.info("Program started")
    logger.warning("If somthing wrong")
    logger.critical("not found")
    result = dz(input("Hello"))
    logger.info("Done!")


if __name__ == "__main__":
    main()