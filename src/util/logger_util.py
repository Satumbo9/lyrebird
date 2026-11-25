import logging 

#Making logger a utility function:

def get_logger(name:str, level:int) -> logging.Logger:
    
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)

    formartter = logging.Formatter(
        '%(asctime)s %(name)-12s %(levelname)-8s %(message)s',
        datefmt='%m-%d-%Y %H:%M'
    )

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

