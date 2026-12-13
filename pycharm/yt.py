import yt_dlp
url = input("Enter URL: ")
yt_dlp.YoutubeDL({}).download([url])
