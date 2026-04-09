from dotenv import load_dotenv
import os


load_dotenv(override=True)


API_TOKEN = os.getenv("API_TOKEN", None)