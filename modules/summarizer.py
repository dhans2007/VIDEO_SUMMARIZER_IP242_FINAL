from transformers import pipeline

# Global summarizer to avoid reloading on every call
_summarizer = None

def get_summarizer():
    global _summarizer
    if _summarizer is None:
        try:
            _summarizer = pipeline("summarization", model="facebook/bart-large-cnn")
        except Exception as e:
            print(f"Failed to load summarizer model: {e}")
    return _summarizer

def summarize_text(text, max_length=150, min_length=50):
    """
    Summarizes a block of text using the BART model.
    """
    try:
        summarizer = get_summarizer()
        if summarizer is None:
            return text[:max_length]
            
        # Perform summarization
        summary = summarizer(text, max_length=max_length, min_length=min_length, do_sample=False)
        
        return summary[0]['summary_text']
    except Exception as e:
        print(f"Error during summarization: {e}")
        return text[:max_length]  # Fallback to truncated text

def summarize_with_timestamps(transcript_data, interval_minutes=5):
    """
    Chunks the transcript into time-based intervals and summarizes each chunk.
    This preserves the temporal context of the video.
    """
    if not transcript_data:
        return []
        
    summaries = []
    current_chunk_text = ""
    chunk_start_time = 0
    interval_seconds = interval_minutes * 60

    for segment in transcript_data:
        current_chunk_text += segment['text'] + " "
        
        # Check if we've reached the interval or the end of the transcript
        if segment['end'] - chunk_start_time >= interval_seconds:
            summary = summarize_text(current_chunk_text.strip())
            summaries.append({
                'timestamp': chunk_start_time,
                'summary': summary
            })
            # Reset for next chunk
            current_chunk_text = ""
            chunk_start_time = segment['end']

    # Summarize the remaining part
    if current_chunk_text.strip():
        summary = summarize_text(current_chunk_text.strip())
        summaries.append({
            'timestamp': chunk_start_time,
            'summary': summary
        })

    return summaries
