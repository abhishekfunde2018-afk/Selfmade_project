import logging

class Logger_class:

    @staticmethod
    def get_logger():
        logger = logging.getLogger() #to create object
        log_file = logging.FileHandler('.\\Logs\\Credkart.log')#file to save logs
        logger.addHandler(log_file)#to create new logs every time
        log_format = logging.Formatter("%(asctime)s - %(name)s - %(funcName)s - %(levelname)s - %(message)s")
        log_file.setFormatter(log_format)#to set log format in log_file
        logger.setLevel(logging.INFO)#to set the level of log
        return logger







