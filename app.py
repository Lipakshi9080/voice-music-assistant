import os

while True:
    song = input("\n🎧 Enter song (or type 'exit'): ")

    if song.lower() == "exit":
        print("👋 Goodbye!")
        break

    print(f"\n🎵 Playing: {song}\n")

    import subprocess
    url = subprocess.getoutput(f'yt-dlp -f bestaudio --get-url "ytsearch1:{song}"')
    os.system(f'mpv --no-video "{url}"')