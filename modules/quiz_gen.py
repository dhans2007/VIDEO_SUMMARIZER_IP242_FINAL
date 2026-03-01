import random
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import sent_tokenize, word_tokenize

# Download necessary NLTK data
try:
    nltk.download('punkt')
    nltk.download('punkt_tab')
    nltk.download('stopwords')
    nltk.download('averaged_perceptron_tagger')
    nltk.download('averaged_perceptron_tagger_eng')
except:
    pass

def generate_quiz(transcript_text, num_questions=5):
    """
    Generates a simple MCQ quiz based on the transcript using keyword extraction.
    This uses a 'fill-in-the-blanks' approach with distractors.
    """
    if not transcript_text or not transcript_text.strip():
        return []
        
    sentences = sent_tokenize(transcript_text)
    stop_words = set(stopwords.words('english'))
    
    quiz = []
    # Filter for meaningful sentences (not too short, not too long)
    candidate_sentences = [s for s in sentences if 10 < len(word_tokenize(s)) < 30]
    random.shuffle(candidate_sentences)

    for sentence in candidate_sentences:
        if len(quiz) >= num_questions:
            break
            
        words = word_tokenize(sentence)
        # Identify nouns as potential keywords for blanks
        tagged = nltk.pos_tag(words)
        keywords = [word for word, pos in tagged if pos.startswith('NN') and word.lower() not in stop_words]
        
        if not keywords:
            continue
            
        answer = random.choice(keywords)
        
        # Create the question by masking the answer
        question_text = sentence.replace(answer, "__________")
        
        # Generate distractors (wrong options) from other nouns in the transcript
        all_words = word_tokenize(transcript_text)
        distractors = list(set([w for w, p in nltk.pos_tag(all_words) 
                               if p.startswith('NN') and w.lower() not in stop_words 
                               and w.lower() != answer.lower() and len(w) > 3]))
        
        if len(distractors) < 3:
            distractors = ["Option A", "Option B", "Option C"] # Fallback
            
        options = random.sample(distractors, 3) + [answer]
        random.shuffle(options)
        
        quiz.append({
            "question": question_text,
            "options": options,
            "answer": answer
        })
        
    return quiz
