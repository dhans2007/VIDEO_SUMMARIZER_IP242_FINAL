from transformers import pipeline
import warnings

# Suppress specific warnings from the transformers library
warnings.filterwarnings("ignore")

def generate_summary(text):
    """
    Summarizes the provided text using a pre-trained Transformer model.
    Handles long text by chunking it into smaller parts.
    """
    try:
        # 1. Handle empty or very short text
        if not text or not text.strip():
            return "No speech detected. The video might be silent, contain only music, or the audio extraction failed."
            
        if len(text.split()) < 50:
            print("Text is too short for summarization. Returning original text.")
            return text

        print("Loading summarization model...")
        # Initialize the summarization pipeline
        # 'facebook/bart-large-cnn' is a larger, more accurate model from Hugging Face
        summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

        # The model has a limit on how much text it can process at once.
        # We split the text into chunks of ~3000 characters.
        max_chunk_size = 3000
        chunks = [text[i:i+max_chunk_size] for i in range(0, len(text), max_chunk_size)]
        
        print(f"Summarizing {len(chunks)} text chunks...")
        summaries = []
        
        for chunk in chunks:
            # Generate summary for this chunk
            # max_length=150: Maximum words in the summary
            # min_length=30: Minimum words
            try:
                output = summarizer(chunk, max_length=150, min_length=30, do_sample=False)
                summary_text = output[0]['summary_text'].strip()
                if summary_text:
                    summaries.append(summary_text)
            except Exception as chunk_error:
                print(f"Error summarizing chunk: {chunk_error}")
                continue
        
        final_summary = " ".join(summaries)
        return final_summary if final_summary else text
    except Exception as e:
        print(f"Error during summarization: {e}")
        return text  # Return original text if summarization fails