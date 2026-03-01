import imageio_ffmpeg
import os
import sys

ffmpeg_path = imageio_ffmpeg.get_ffmpeg_exe()
ffmpeg_dir = os.path.dirname(ffmpeg_path)
print(ffmpeg_dir)
