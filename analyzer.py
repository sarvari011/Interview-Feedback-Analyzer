import re
import language_tool_python
from collections import Counter


FILLER_WORDS = [
    "um", "uh", "actually", "basically",
    "like", "you know", "literally"
]
tool = language_tool_python.LanguageTool('en-US')


def analyze_response(text):
    words = re.findall(r'\b[a-zA-Z]+\b', text.lower())

    word_count = len(words)

    sentences = re.split(r'[.!?]+', text)
    sentence_count = len([s for s in sentences if s.strip()])

    filler_count = 0
    found_fillers = []
    repetition_penalty = 0
    matches = tool.check(text)
    grammar_errors = len(matches)
    grammar_suggestions = []
    for match in matches[:5]:
        grammar_suggestions.append({
             "message": match.message,
             "suggestion": match.replacements[:3]
               })


    for filler in FILLER_WORDS:
        count = text.lower().count(filler)
        filler_count += count

        if count > 0:
            found_fillers.append(f"{filler} ({count})")

    word_freq = Counter(words)

    repeated_words = {
        word: count
        for word, count in word_freq.items()
        if count > 2 and len(word) > 2
    }

    score = 100
    # Filler words
    score -= filler_count * 3

# Too short answers
    if word_count < 50: 
        score -= 10

# Too long answers
    if word_count > 250:
        score -= 10

# Very few sentences
    if sentence_count < 3:
        score -= 10

    if word_count < 30:
        score -= 15

    score = max(score, 0)
    for word, count in repeated_words.items():
        repetition_penalty += (count - 2) * 2
    score -= repetition_penalty

    print("DEBUG:", {
         "grammar_errors": grammar_errors,
         "grammar_suggestions": grammar_suggestions
         })

    return {
        "word_count": word_count,
        "sentence_count": sentence_count,
        "filler_count": filler_count,
        "fillers_found": found_fillers,
        "repeated_words": repeated_words,
        "grammar_errors": grammar_errors,
        "grammar_suggestions": grammar_suggestions,
        "score": score
    }