import webbrowser
import urllib.parse

def play_song(command):
    song = command.replace("play", "").strip()
    query = urllib.parse.quote(song)
    url = f"https://www.youtube.com/results?search_query={query}"
    webbrowser.open(url)