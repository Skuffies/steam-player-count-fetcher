import requests

APPID = 823130  # Totally Accurate Battlegrounds

url = f"https://api.steampowered.com/ISteamUserStats/GetNumberOfCurrentPlayers/v1/?appid={APPID}"

try:
    r = requests.get(url, timeout=5)
    data = r.json()
    print(f"Players\n{data['response']['player_count']}")
    input()
except Exception:
    print("?")