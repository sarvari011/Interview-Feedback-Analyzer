import streamlit as st
from analyzer import analyze_response
from feedback import generate_feedback

st.set_page_config(
    page_title="AI Interview Feedback Analyzer",
    page_icon="🎤"
)

st.title("🎤 AI Interview Feedback Analyzer")

question = st.selectbox(
    "Select Interview Question",
    [
        "Tell me about yourself",
        "What are your strengths?",
        "Why should we hire you?",
        "Describe a challenging situation."
    ]
)

answer = st.text_area(
    "Enter Your Answer",
    height=200
)

if st.button("Analyze Response"):

    if answer.strip():

        result = analyze_response(answer)
        st.write(result.keys())
        st.write(result)
        feedback = generate_feedback(result)

        st.subheader("Analysis Report")

        st.metric("Score", f"{result['score']}/100")

        if result["score"] >= 90:
            st.success("Excellent Response")

        elif result["score"] >= 80:
            st.success("Very Good Response")

        elif result["score"] >= 70:
            st.info("Good Response")

        elif result["score"] >= 60:
            st.warning("Average Response")

        else:
            st.error("Needs Improvement")

        st.metric("Word Count", result["word_count"])
        st.metric("Sentence Count", result["sentence_count"])
        st.metric("Filler Words", result["filler_count"])
        st.metric("Grammar Errors", result["grammar_errors"])

        st.write("### Fillers Found")
        st.write(result["fillers_found"])

        st.write("### Repeated Words")
        st.write(result["repeated_words"])
        st.write("### Grammar Suggestions")
        for item in result["grammar_suggestions"]:
            st.write(f"❌ {item['message']}")
            st.write(f"✅ Suggestions: {item['suggestion']}")

        st.write("### Feedback")
        for item in feedback:
            st.write(f"✅ {item}")

    else:
        st.warning("Please enter your answer.")