import os
from spotipy import Spotify
from spotipy.oauth2 import SpotifyOAuth



PRIVATE = "https://open.spotify.com/playlist/7LJuXx7s5pn1Mv7net2Kgh"#403
PUBLIC_PLA= "https://open.spotify.com/playlist/4UmZSmaUwDbSjOWE2cDKPz?si=i6tMYZvvQDmjojHt7qtaZg"#TODO 403
ROCK_CLASSICS = "https://open.spotify.com/playlist/37i9dQZF1DWXRqgorJj26U?si=-PN9W_ddSEymacOf1ZH04g"#TODO: 404
MAROC = "https://open.spotify.com/playlist/5RPB4gIQU7h6NRLACDLeEB?si=BfgJXpkhSIWn0Yyyjdb2UQ"
OLDIES = "https://open.spotify.com/playlist/5IliCH6I1dlobZwRJ829jH?si=Y3f2dHolR9ieKlJs-McHiA"#TODO:403
MUSIK = "https://open.spotify.com/playlist/7jyI0AQqgXOQQ4EMvNMCKb?si=yf941nb_RcGw44rV1p6eng"#TODO: 403
LINKMYPUBLIC = "https://open.spotify.com/playlist/7Kiq4guuif3pcEpogcyeig?si=NfUOb_slSFmG0YED8-TPKQ"
LINKMYPUBLIC2 = "https://open.spotify.com/playlist/3F5sqfRHZW90nYSXbXlAoG?si=-oITwZJ3TIu93dPmzwc1vA"
DEUTSCHE = "https://open.spotify.com/playlist/2uQHYq5i6ATzaCRSuTPyEw?si=WPZxx0bDTpuEicDBuRWZ0A"

ALBUM = "https://open.spotify.com/intl-de/album/3Us57CjssWnHjTUIXBuIeH?si=g03dGHb6QP2f3UlSztc7Lg"

def analyze_playlist(link, limi):
    print("lol")
    REDIRECT_URL = "http://127.0.0.1:5000/callback"
    CLIENT_ID = "a02ba92af65d4090b71c8fe0b45fcdf1"
    
    scope = "playlist-read-private playlist-read-collaborative user-library-read"
    sp_oauth = SpotifyOAuth(
        client_id=CLIENT_ID,
        client_secret=CLIENT_SECRET,
        redirect_uri=REDIRECT_URL,
        scope=scope,
        show_dialog=True
    )
    sp = Spotify(auth_manager=sp_oauth)

    if "playlist" in link:
        data = sp.playlist_tracks(link,limit=limi)
        song_list = [
         [
        track['item']['external_urls']['spotify'],
        track['item']['name'], 
        track['item']['artists'][0]['name'], 
        track['item']['album']['release_date'][:4]
        ] 
        for track in data['items']
        ]
        return (song_list)

    elif "album" in link:
        album_details = sp.album(link)
        album_year = album_details['release_date'][:4]
        result = sp.album_tracks(link,limit=limi)
        song_list = [
    [
        track['external_urls']['spotify'],
        track['name'], 
        track['artists'][0]['name'], 
        album_year
    ] 
    for track in result['items']
]
        return (song_list)
        
    
    return
    

if __name__ == "__main__":
    songs = analyze_playlist(ALBUM,10)
    #for s in songs:
    #    print(s)