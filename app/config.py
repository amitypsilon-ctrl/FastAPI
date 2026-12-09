from dotenv import load_dotenv
import os

load_dotenv()


class Settings:
    Api_Key = os.getenv("API_KEY")


setting = Settings()