import logging 
from pathlib import Path

#Making logger a utility function:

def get_logger(name:str, level:int) -> logging.Logger:
    
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)

    # Prevent duplicate handlers 
    if logger.handlers:
        return logger

    # Create logs directory 
    log_dir = Path("logs")
    log_dir.mkdir(parents=True, exist_ok=True)

    # Log File 
    log_file = log_dir / f"{name}.log"

    formartter = logging.Formatter(
        '%(asctime)s %(name)-12s %(levelname)-8s %(message)s',
        datefmt='%m-%d-%Y %H:%M'
    )

    # File handler 
    file_handler = logging.FileHandler(log_file,encoding="utf-8") 
    file_handler.setLevel(level)
    file_handler.setFormatter(formartter)
    logger.addHandler(file_handler)

    # Stream Handler
    stream_handler = logging.StreamHandler()
    stream_handler.setLevel(level)
    stream_handler.setFormatter(formartter)
    logger.addHandler(stream_handler)


    return logger


#For testing purpose: 

if __name__ == '__main__':
    logger = get_logger('myapp', level=logging.DEBUG)
    logger.warning("Testing my code if works")
    print(logger.handlers)
    print(logging.basicConfig)

