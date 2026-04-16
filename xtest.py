import spotipy
from spotipy.oauth2 import SpotifyOAuth

# 1. Deine Zugangsdaten (Am besten hier bald durch os.getenv ersetzen!)
CLIENT_ID = "a02ba92af65d4090b71c8fe0b45fcdf1"
CLIENT_SECRET = "f6146be1ae5046feba41f01a77e41c05"
REDIRECT_URI = "http://127.0.0.1:5000/callback"

# 2. Berechtigungen festlegen
scope = "user-modify-playback-state user-read-playback-state"

# 3. Verbindung aufbauen
sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id=CLIENT_ID,
    client_secret=CLIENT_SECRET,
    redirect_uri=REDIRECT_URI,
    scope=scope,
    open_browser=True # Öffnet den Browser automatisch beim ersten Mal
))

def play_song_by_name(song_name):
    try:
        # Suche nach dem Song
        results = sp.search(q=song_name, limit=1, type='track')
        items = results['tracks']['items']
        
        if not items:
            print("Song leider nicht gefunden.")
            return

        track = items[0]
        track_uri = track['uri']
        
        print(f"Gefunden: {track['name']} von {track['artists'][0]['name']}")
        
        # Song abspielen
        # WICHTIG: Die Spotify App muss auf deinem Mac/Handy offen sein!
        sp.start_playback(uris=[track_uri])
        print("Musik gestartet! 🎶")

    except Exception as e:
        print(f"Fehler: {e}")
        print("Tipp: Öffne deine Spotify App und spiele kurz einen Song manuell ab, damit ein Gerät 'aktiv' ist.")

# --- HAUPTPROGRAMM ---
if __name__ == "__main__":
    x= True
    while x:
        gesuchter_song = input("Welchen Song möchtest du hören? ")
        if (gesuchter_song == "exit"):
            x=False
        else:
            play_song_by_name(gesuchter_song)