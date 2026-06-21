def generate_feedback(result):

    feedback = []

    if result["word_count"] < 50:
        feedback.append("Your answer is a bit short. Add more details.")

    if result["filler_count"] > 3:
        feedback.append("Try reducing filler words.")

    if result["score"] >= 85:
        feedback.append("Good overall response.")
    if result["repeated_words"]:
        feedback.append(
        "Avoid repeating the same words too frequently."
        )    

    return feedback