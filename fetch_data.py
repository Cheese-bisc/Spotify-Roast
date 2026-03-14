def get_top_tracks(sp):
    results_ttracks = sp.current_user_top_tracks(limit=20)

    return results_ttracks["items"]
