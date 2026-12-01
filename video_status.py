import requests
import json
import os 
from dotenv import load_dotenv

load_dotenv(dotenv_path="./.env")

API_KEY = os.getenv("API_KEY")
CHANNEL_HANDLE = "MrBeast"
MAX_RESULTS = 50


def get_playlist_id():
    try:
        url = f"https://youtube.googleapis.com/youtube/v3/channels?part=contentDetails&forHandle={CHANNEL_HANDLE}&key={API_KEY}"

        response = requests.get(url)
        #print(response)

        response.raise_for_status()

        data = response.json()
        #print(json.dumps(data, indent=4))

        items = data["items"][0]
        uploads_playlist_id = items["contentDetails"]["relatedPlaylists"]["uploads"]
        #print(uploads_playlist_id)

        return uploads_playlist_id

    except requests.exceptions.RequestException as e:
        raise e


def get_video_ids(playlist_id):
    try:
        base_url = f"https://youtube.googleapis.com/youtube/v3/playlistItems?part=contentDetails&maxResults={MAX_RESULTS}&playlistId={playlist_id}&key={API_KEY}"

        video_ids = []

        page_token = None

        while True:

            if page_token:
                base_url = f"{base_url}&pageToken={page_token}"
        
            response = requests.get(base_url)
            #print(response)
            
            response.raise_for_status()

            data = response.json()
            #print(json.dumps(data, indent=4))

            for item in data.get("items", []):
                video_id = item["contentDetails"]["videoId"]
                video_ids.append(video_id)

            page_token = data.get("nextPageToken")

            if not page_token:
                break

        return video_ids
    
    except requests.exceptions.RequestException as e:
        raise e


if __name__ == "__main__":

    playlist_id = get_playlist_id()
    print(get_video_ids(playlist_id))




