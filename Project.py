from moviepy import VideoFileClip
import os

print("=== Video to Audio Converter ===")

video_path = input("Enter video file path (drag & drop video here): ").strip('"')
audio_output = input("Enter output audio name (without .mp3): ")

# Append .mp3 extension automatically
audio_output = audio_output + ".mp3"

if not os.path.exists(video_path):
    print(f"\n Error: File not found -> {video_path}")
else:
    try:
        print("\nLoading video...")
        clip = VideoFileClip(video_path)

        print("Extracting audio...")
        clip.audio.write_audiofile(audio_output, codec="mp3")

        clip.close()
        print(f"\nConversion Successful!\nAudio saved as: {audio_output}")

    except Exception as e:
        print("Error:", e)
