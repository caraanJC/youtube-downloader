import yt_dlp

def download_video(url):
    ydl_opts = {
        'format': 'bestvideo+bestaudio/best',  # Downloads best quality video & audio
        'outtmpl': '%(title)s.%(ext)s',        # Saves file as "Video Title.extension"
        'merge_output_format': 'mp4',          # Merges streams into MP4 format

        # Subtitle settings
        'writesubtitles': True,         # Download subtitles
        'writeautomaticsub': True,      # Include auto-generated ones
        'subtitleslangs': ['en'],       # Specifically target English
        'embedsubs': True,              # Embed them into the video file
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

video_url = input("Enter YouTube URL: ")
download_video(video_url)
