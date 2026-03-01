import imageio_ffmpeg
import os
try:
    path = imageio_ffmpeg.get_ffmpeg_exe()
    print(f"Path: {path}")
    print(f"Exists: {os.path.exists(path)}")
except Exception as e:
    print(f"Error: {e}")
