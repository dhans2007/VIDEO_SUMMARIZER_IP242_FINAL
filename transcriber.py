import whisper
import warnings
import numpy as np
try:
    from moviepy.editor import AudioFileClip
except ImportError:
    from moviepy import AudioFileClip

# Suppress specific warnings from Whisper/Torch if necessary
warnings.filterwarnings("ignore")

def transcribe_audio(audio_path, model_size="medium"):
    """
    Transcribes audio file to text using OpenAI Whisper.
    """
    try:
        print(f"Loading Whisper model ({model_size})...")
        model = whisper.load_model(model_size)
        
        print(f"Transcribing {audio_path}...")
        
        # Load audio using MoviePy to bypass system FFMPEG requirement
        # Whisper expects a 16kHz mono float32 array
        clip = AudioFileClip(audio_path)
        audio_array = clip.to_soundarray(fps=16000)
        clip.close()

        # Convert stereo to mono if necessary
        if audio_array.ndim > 1:
            audio_array = audio_array.mean(axis=1)
        
        # Check for silence to help debug "No speech detected" errors
        max_amplitude = np.max(np.abs(audio_array))
        print(f"Audio Max Amplitude: {max_amplitude:.4f}")
        if max_amplitude < 0.01:
            print("WARNING: The extracted audio file appears to be silent.")
        
        # Normalize audio volume to max 1.0 to help Whisper hear quiet speech
        if max_amplitude > 0:
            audio_array = audio_array / max_amplitude

        # Force English language detection to improve accuracy on short clips
        # condition_on_previous_text=False prevents the model from getting stuck on silence
        result = model.transcribe(audio_array.astype(np.float32), fp16=False, language='en', condition_on_previous_text=False, beam_size=5, best_of=5)
        return result["text"]
    except Exception as e:
        print(f"Error during transcription: {e}")
        raise e