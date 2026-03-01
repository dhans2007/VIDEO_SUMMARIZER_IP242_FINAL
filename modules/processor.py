import os
import yt_dlp
from werkzeug.utils import secure_filename
from moviepy import VideoFileClip

def download_youtube_video(url, output_path='uploads'):
    """
    Downloads a video from YouTube using yt-dlp.
    """
    ydl_opts = {
        'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
        'outtmpl': os.path.join(output_path, '%(title)s.%(ext)s'),
    }
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            return ydl.prepare_filename(info)
    except Exception as e:
        print(f"Error downloading YouTube video: {e}")
        return None

def save_uploaded_file(file, upload_folder='uploads'):
    """
    Saves a file uploaded via Flask request.
    """
    if file and file.filename != '':
        filename = secure_filename(file.filename)
        filepath = os.path.join(upload_folder, filename)
        file.save(filepath)
        return filepath
    return None

def extract_audio(video_path):
    """
    Extracts audio from a video file and saves it as .mp3.
    """
    try:
        audio_path = os.path.splitext(video_path)[0] + ".mp3"
        video = VideoFileClip(video_path)
        
        if video.audio is None:
            video.close()
            print("Video has no audio track.")
            return None
            
        video.audio.write_audiofile(audio_path)
        video.close()
        return audio_path
    except Exception as e:
        print(f"Error extracting audio: {e}")
        return None
