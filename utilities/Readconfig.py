import configparser

config = configparser.RawConfigParser()
config.read(".\\Configurations\\config.ini")

class readconfig:

    @staticmethod
    def get_register_url():
        return config.get("URL","register_url")

    @staticmethod
    def get_login_url():
        return config.get("URL","login_url")

    @staticmethod
    def get_home_url():
        return config.get("URL","home_url")

    @staticmethod
    def get_email():
        return config.get("login_data","email")

    @staticmethod
    def get_password():
        return config.get("login_data","password")




