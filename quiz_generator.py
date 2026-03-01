import random
import re

def generate_quiz(text):
    """
    Generates a simple multiple-choice quiz from the text.
    Uses keyword extraction to create fill-in-the-blank questions.
    """
    if not text or len(text) < 100:
        return []

    # Split into sentences (simple split by punctuation)
    sentences = [s.strip() for s in re.split(r'[.!?]', text) if len(s.split()) > 5]
    
    quiz = []
    # Identify potential keywords (words longer than 4 characters)
    all_words = re.findall(r'\b\w+\b', text)
    candidates = [w for w in all_words if len(w) > 4]
    
    # If not enough content, return empty
    if len(candidates) < 5:
        return []

    # Select up to 5 random sentences for questions
    selected_sentences = random.sample(sentences, min(5, len(sentences)))
    
    for sentence in selected_sentences:
        words = re.findall(r'\b\w+\b', sentence)
        long_words = [w for w in words if len(w) > 4]
        
        if not long_words:
            continue
            
        # Pick a random keyword to blank out as the answer
        answer = random.choice(long_words)
        question = sentence.replace(answer, "_______")
        
        # Generate 3 distractors (wrong answers) from other words in the text
        distractors = set()
        while len(distractors) < 3:
            d = random.choice(candidates)
            if d.lower() != answer.lower():
                distractors.add(d)
        
        options = list(distractors) + [answer]
        random.shuffle(options)
        
        quiz.append({
            'question': question,
            'options': options,
            'answer': answer
        })
        
    return quiz