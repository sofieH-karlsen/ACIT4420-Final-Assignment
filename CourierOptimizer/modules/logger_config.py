import logging

# https://realpython.com/python-logging/

def setup_logger(log_file="run.log"):
    logging.basicConfig(
        filename=log_file,
        level=logging.INFO,
        encoding="utf-8",
        format="{asctime} - {levelname} - {message}",
        style="{",
        datefmt="%Y-%m-%d %H:%M:%S",
        filemode="a",
    )
