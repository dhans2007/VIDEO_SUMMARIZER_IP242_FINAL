import re

def extract_structured_info(transcript_data):
    """
    Parses the transcript to categorize information into 
    Definitions, Key Concepts, Examples, and Conclusion.
    """
    if not transcript_data:
        return {
            "definitions": [],
            "key_concepts": [],
            "examples": [],
            "conclusion": ""
        }
        
    structured_data = {
        "definitions": [],
        "key_concepts": [],
        "examples": [],
        "conclusion": []
    }

    # Heuristic patterns for academic content
    patterns = {
        "definitions": [r"is defined as", r"refers to", r"means that", r"is known as"],
        "examples": [r"for example", r"for instance", r"such as", r"consider the case"],
        "key_concepts": [r"important to note", r"key point", r"crucial aspect", r"fundamental principle"],
        "conclusion": [r"in summary", r"to conclude", r"finally", r"overall"]
    }

    total_segments = len(transcript_data)
    
    for i, segment in enumerate(transcript_data):
        text = segment['text'].lower()
        
        # Check for Definitions
        if any(re.search(p, text) for p in patterns["definitions"]):
            structured_data["definitions"].append(segment['text'])
        
        # Check for Examples
        elif any(re.search(p, text) for p in patterns["examples"]):
            structured_data["examples"].append(segment['text'])
            
        # Check for Key Concepts
        elif any(re.search(p, text) for p in patterns["key_concepts"]):
            structured_data["key_concepts"].append(segment['text'])

    # Heuristic: The last 10% of the video is often the conclusion
    conclusion_start_idx = int(total_segments * 0.9)
    conclusion_segments = transcript_data[conclusion_start_idx:]
    structured_data["conclusion"] = " ".join([s['text'] for s in conclusion_segments])

    # Fallback: If sections are empty, use specific segments as samples
    if not structured_data["key_concepts"] and total_segments > 5:
        structured_data["key_concepts"] = [transcript_data[total_segments // 2]['text']]

    return structured_data
