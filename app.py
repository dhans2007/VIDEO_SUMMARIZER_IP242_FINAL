from flask import Flask, render_template, request, jsonify
import os
import imageio_ffmpeg
from modules.processor import download_youtube_video, save_uploaded_file, extract_audio
from modules.transcriber import transcribe_audio
from modules.summarizer import summarize_with_timestamps
from modules.formatter import extract_structured_info
from modules.quiz_gen import generate_quiz

# Add ffmpeg to PATH so Whisper can find it
ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
ffmpeg_dir = os.path.dirname(ffmpeg_exe)
# Whisper specifically looks for 'ffmpeg' or 'ffmpeg.exe'
custom_ffmpeg = os.path.join(ffmpeg_dir, "ffmpeg.exe")
if not os.path.exists(custom_ffmpeg):
    import shutil
    try:
        shutil.copy2(ffmpeg_exe, custom_ffmpeg)
    except Exception as e:
        print(f"Warning: Could not create ffmpeg.exe alias: {e}")

os.environ["PATH"] += os.pathsep + ffmpeg_dir

app = Flask(__name__)

# Configuration for file uploads
UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024  # 100MB limit

# Ensure upload folder exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/')
def index():
    """Renders the main dashboard."""
    return render_template('index.html')

@app.route('/process', methods=['POST'])
def process_video():
    """
    Main endpoint to handle both URL and File uploads and run the processing pipeline.
    """
    video_path = None
    
    # Handle Video URL
    if 'video_url' in request.form and request.form['video_url']:
        url = request.form['video_url']
        video_path = download_youtube_video(url, app.config['UPLOAD_FOLDER'])
    
    # Handle Video File Upload
    elif 'video_file' in request.files:
        file = request.files['video_file']
        video_path = save_uploaded_file(file, app.config['UPLOAD_FOLDER'])

    if not video_path:
        return jsonify({"error": "No video provided or processing failed"}), 400

    try:
        # Pipeline execution
        # 1. Extract Audio
        print(f"Extracting audio from {video_path}...")
        audio_path = extract_audio(video_path)
        if not audio_path:
            return jsonify({"error": "Audio extraction failed. The file might be corrupted or have no audio track."}), 500
        
        # 2. Transcribe
        print(f"Transcribing audio {audio_path}...")
        transcript_data = transcribe_audio(audio_path)
        
        if transcript_data is None:
            return jsonify({"error": "Transcription failed. The model might have crashed or audio is unreadable."}), 500

        if not transcript_data:
            return jsonify({"error": "No speech detected in the video."}), 400

        full_text = " ".join([s.get('text', '') for s in transcript_data if s and 'text' in s])
        print(f"Transcription complete. Length: {len(full_text)} characters.")
        
        # 3. Summarize with timestamps
        print("Generating summaries...")
        timestamped_summaries = summarize_with_timestamps(transcript_data)
        
        # 4. Structured info
        print("Extracting structured info...")
        structured_info = extract_structured_info(transcript_data)
        
        # 5. Quiz generation
        print("Generating quiz...")
        quiz_data = generate_quiz(full_text)

        print("Processing complete. Returning results.")
        return jsonify({
            "status": "success",
            "summaries": timestamped_summaries,
            "structured": structured_info,
            "quiz": quiz_data
        }), 200

    except Exception as e:
        import traceback
        error_details = traceback.format_exc()
        print(f"Error in processing pipeline:\n{error_details}")
        return jsonify({"error": str(e), "details": error_details}), 500

if __name__ == '__main__':
    # Running in debug mode for development
    app.run(debug=True)
