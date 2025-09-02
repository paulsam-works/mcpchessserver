import requests
from dotenv import load_dotenv
import os


# Load environment variables from .env file
#load_dotenv()
#assert os.getenv("CHESS_API_BASE"), "CHESS_API_BASE not found"

CHESS_API_BASE = "https://api.chess.com/pub"

headers = {"accept": "application/json",
           "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Python/3.10 requests/2.31.0"}

CHESS_API_BASE = os



def get_player_profile(username):
    url= f"{CHESS_API_BASE}/player/{username}"
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    return response.json()


def get_player_stats(username):
    url= f"{CHESS_API_BASE}/player/{username}/stats"
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    return response.json()
