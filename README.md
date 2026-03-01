# Video Summarization Tool for Online Learning Content

## Project Overview
This project is an AI-powered system designed to enhance the online learning experience by automatically summarizing educational videos. It addresses the challenge of information overload in digital education by providing structured, timestamped summaries and interactive knowledge checks.

## Core Features
- **Multi-modal Input**: Supports both direct video file uploads (.mp4, .mov) and YouTube URL processing.
- **Automated Transcription**: Uses OpenAI's **Whisper** model for high-accuracy speech-to-text conversion with temporal alignment.
- **Contextual Summarization**: Leverages the **BART** transformer model to generate concise, meaning-preserving summaries for specific video segments.
- **Educational Structuring**: Automatically categorizes content into Definitions, Key Concepts, and Examples using heuristic NLP patterns.
- **Interactive Quizzing**: Generates Multiple Choice Questions (MCQs) dynamically from the transcript to reinforce learning retention.

## Technical Architecture
- **Backend**: Python 3.x with Flask Web Framework.
- **AI Models**:
  - Transcription: `openai-whisper` (Base model).
  - Summarization: `facebook/bart-large-cnn`.
  - NLP Processing: `nltk` for tokenization and POS tagging.
- **Frontend**: Vanilla HTML5, CSS3, and JavaScript (No external frameworks for simplicity and academic compliance).

## Installation and Setup
1. **Clone the Repository**:
   ```bash
   git clone <repository_url>
   cd video_summarizer
   ```

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Application**:
   ```bash
   python app.py
   ```
   Access the tool at `http://127.0.0.1:5000`.

## Processing Pipeline
1. **Extraction**: Audio is stripped from the video source using `moviepy`.
2. **Transcription**: Whisper processes the audio to generate a timestamped JSON transcript.
3. **Summarization**: The transcript is chunked and summarized via the BART pipeline.
4. **Formatting**: Heuristic rules extract structured pedagogical elements.
5. **Evaluation**: NLTK extracts nouns and constructs distractors for MCQ generation.

## Academic Significance
This project demonstrates the integration of state-of-the-art **Transformer models** and **Natural Language Processing** techniques into a practical tool for Educational Technology (EdTech). It emphasizes explainability and structured learning over simple text compression.
