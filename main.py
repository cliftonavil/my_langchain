import os

from dotenv import load_dotenv

load_dotenv()

print(os.environ.get("OPEN_API_KEY"))
