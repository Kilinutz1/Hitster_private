from spotipy import Spotify
from spotipy.oauth2 import SpotifyOAuth
from flask import Flask, session, url_for, redirect, request
import os
from spotipy.cache_handler import FlaskSessionCacheHandler


#app= Flask(__name__)
#app.config['SECRET_KEY'] = os.urandom(64)
#cachehandler = FlaskSessionCacheHandler(session)



CLIENT_ID = "a02ba92af65d4090b71c8fe0b45fcdf1"
CLIENT_SECRET = "f6146be1ae5046feba41f01a77e41c05"
scope = "playlist-read-private"

sp_oauth = SpotifyOAuth(
    client_id=CLIENT_ID,
    client_secret=CLIENT_SECRET,
    redirect_uri="http://127.0.0.1:5000/callback",
    scope=scope,
 #   cache_handler=cachehandler,
    show_dialog=True
)
sp = Spotify(auth_manager=sp_oauth)


# @app.route('/')
# def home():
#     if not sp_oauth.validate_token(cachehandler.get_cached_token()):
#         auth_url = sp_oauth.get_authorize_url()
#         return redirect(auth_url)
#     return redirect(url_for('get_playlist'))

# @app.route('/callback')
# def callback():
#     sp_oauth.get_access_token(request.args['code'])
#     return redirect(url_for('get_playlist'))

# @app.route('/get_playlist')
# def get_playlist():
#     if not sp_oauth.validate_token(cachehandler.get_cached_token()):
#         auth_url = sp_oauth.get_authorize_url()
#         return redirect(auth_url)
#     playlist = sp.current_user_playlists()
#     playlist_info = [(pl['name'],pl['external_urls']['spotify'])for pl in playlist['items']]
#     playlist_html = '<br>'.join([f'{name}: {url}' for name, url in playlist_info])
#     return playlist_html

# @app.route('/logout')
# def logout():
#     session.clear()
#     return redirect(url_for('home'))


def analyze_playlist(playlist_url):
    try:
        # 1. Daten abrufen
        results = sp.playlist_items(playlist_id=playlist_url)
        tracks = results['items']
        print("made it here!!!!!!\n")
        # 2. Paging: Falls die Playlist mehr als 100 Songs hat
        while results['next']:
            results = sp.next(results)
            tracks.extend(results['items'])

        print(f"--- Playlist enthält {len(tracks)} Songs ---")
        
        # 3. Nur die Namen (und optional Interpreten) ausgeben
        for item in tracks:
            track = item['track']
            if track: 
                # Gibt: "Songname - Interpret" aus
                print(f"- {track['name']} - {track['artists'][0]['name']}")

    except Exception as e:
        print(f"Ein Fehler ist aufgetreten: {e}")

# Teste es mit DEINER Playlist URL oder einer öffentlichen
# Tipp: Nimm eine deiner eigenen Playlists, um den Zugriff zu testen
playlist_link = "https://open.spotify.com/playlist/4p8SWcJmnPMfBysairzSiZ?" 
analyze_playlist(playlist_link)

# if __name__=='__main__':
#     app.run(debug=True)