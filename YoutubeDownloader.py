from pytube import YouTube
import os

link = str(input("Link: "))
yt = YouTube(link)

while 1:

    print("mp3 or mp4")
    selection = input()

    if(selection=="mp3"):
        print("Downloading...")
        video = yt.streams.filter(only_audio=True).first().download()
        new_name = os.path.splitext(video)
        os.rename(video, new_name[0] + '.mp3')
        break
    elif(selection=="mp4"):
        print("Downloading...")
        video = yt.streams.get_highest_resolution()
        break
    else:
        continue

video.download()
print("Downloaded!")