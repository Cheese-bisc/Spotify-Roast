import spotify_auth
import fetch_data


def main():
    sp = spotify_auth.validate_user()

    top_tracks = fetch_data.get_top_tracks(sp)
    for i, t in enumerate(top_tracks, start=1):
        print(f"{i}. {t['name']} – {t['artists'][0]['name']}")


if __name__ == "__main__":
    main()
