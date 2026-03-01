import whisper

# Global model to avoid reloading on every call
_whisper_model = None

def get_whisper_model(model_type="tiny"):
    global _whisper_model
    if _whisper_model is None:
        try:
            _whisper_model = whisper.load_model(model_type)
        except Exception as e:
            print(f"Failed to load Whisper model: {e}")
    return _whisper_model

def transcribe_audio(audio_path, model_type="tiny"):
    """
    Transcribes audio to text with timestamps using the Whisper model.
    model_type options: 'tiny', 'base', 'small', 'medium', 'large'
    'tiny' is the fastest and uses the least memory.
    """
    try:
        import traceback
        # Load the model (this may take time on the first run as it downloads)
        model = get_whisper_model(model_type)
        if model is None:
            print("Whisper model failed to load.")
            return None
            
        # Transcribe with timestamp information
        print(f"Starting Whisper transcription on {audio_path} using {model_type} model...")
        result = model.transcribe(audio_path, verbose=False, fp16=False) # fp16=False is safer for CPU
        
        # Extract segments which contain text and timestamp info
        transcript_data = []
        segments = result.get('segments', [])
        if segments is None:
            segments = []
            
        for segment in segments:
            transcript_data.append({
                'start': segment['start'],
                'end': segment['end'],
                'text': segment['text'].strip()
            })
            
        return transcript_data
    except Exception as e:
        print(f"Error during transcription:\n{traceback.format_exc()}")
        return None

def format_timestamp(seconds):
    """
    Helper to convert seconds into HH:MM:SS format.
    """
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    seconds = int(seconds % 60)
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"
