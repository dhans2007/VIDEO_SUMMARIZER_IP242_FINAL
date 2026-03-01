import os
try:
    from moviepy.editor import AudioFileClip
except ImportError:
    from moviepy import AudioFileClip

def extract_audio(video_path, output_path):
    """
    Extracts audio from a video file and saves it as an MP3.
    
    Args:
        video_path (str): Path to the source video file.
        output_path (str): Path where the extracted audio should be saved.
        
    Returns:
        str: The path to the extracted audio file, or None if failed.
    """
    if not os.path.exists(video_path):
        raise FileNotFoundError(f"Video file not found: {video_path}")

    audio = None
    try:
        # Load the file as an audio clip directly.
        # This works for video files too and avoids video stream decoding errors.
        audio = AudioFileClip(video_path)
        audio.write_audiofile(output_path, codec='pcm_s16le', logger=None)
        return output_path
    except Exception as e:
        print(f"Error extracting audio: {e}")
        raise e
    finally:
        if audio:
            audio.close()