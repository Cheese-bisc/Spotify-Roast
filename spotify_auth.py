import spotipy
from spotipy.oauth2 import SpotifyOAuth
import os
from dotenv import load_dotenv

load_dotenv()


def ask_yes_no(prompt: str, default_yes=True) -> bool:
    hint = "Y/n" if default_yes else "y/N"

    while True:
        ans = input(f"{prompt} {hint}").strip().lower()

        if ans == "":
            return default_yes
        if ans in ("y", "yes"):
            return True
        if ans in ("n", "no"):
            return False

        print("Please enter a choice")


def new_user():
    if not ask_yes_no("Do you wish to continue with the previous login ? ", False):
        if os.path.exists(".cache"):
            os.remove(".cache")
        return get_spotify_user()
    else:
        return get_spotify_user()


def get_spotify_user():
    scope = "user-top-read playlist-read-private"
    sp = spotipy.Spotify(auth_manager=SpotifyOAuth(scope=scope))
    return sp


def validate_user():
    if os.path.exists(".cache"):
        return new_user()
    else:
        return get_spotify_user()
