import os
from pydub import AudioSegment
from pydub.generators import Sine

def create_beep(duration_ms=100, freq=440):
    return Sine(freq).to_audio_segment(duration=duration_ms).apply_gain(-10)

def finalize():
    # Paths to rendered videos
    video_paths = [
        "media/videos/scene_intro/480p15/IntroScene.mp4",
        "media/videos/scene_technical/480p15/TechnicalScene.mp4",
        "media/videos/scene_freedom/480p15/FreedomScene.mp4"
    ]
    
    # Check if files exist
    for p in video_paths:
        if not os.path.exists(p):
            print(f"Error: {p} not found")
            return

    # Concatenate videos using ffmpeg
    with open("file_list.txt", "w") as f:
        for p in video_paths:
            f.write(f"file '{p}'\n")
    
    os.system("ffmpeg -f concat -safe 0 -i file_list.txt -c copy intermediate_video.mp4")
    
    # Create simple sound design (placeholders)
    # In a real scenario, we would use actual music files. 
    # Here we generate a simple background hum and some beeps for transitions.
    duration_sec = 60 # Approximate duration for the demo
    background_hum = Sine(100).to_audio_segment(duration=duration_sec*1000).apply_gain(-20)
    
    # Add some "glitch" sounds at specific times
    glitch = create_beep(50, 880) + create_beep(50, 440)
    full_audio = background_hum.overlay(glitch, position=5000) # 5s mark
    full_audio = full_audio.overlay(glitch, position=15000) # 15s mark
    
    full_audio.export("final_audio.mp3", format="mp3")
    
    # Merge audio and video
    os.system("ffmpeg -i intermediate_video.mp4 -i final_audio.mp3 -c:v copy -c:a aac -map 0:v:0 -map 1:a:0 final_video.mp4")
    print("Final video created: final_video.mp4")

if __name__ == "__main__":
    finalize()
