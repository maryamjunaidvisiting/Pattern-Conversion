import streamlit as st
from pathlib import Path

PASSAGES_FILE = "passages.txt"

# Load passages from file
def load_passages():
    p = Path(PASSAGES_FILE)
    if not p.exists():
        return {}
    blocks = p.read_text(encoding="utf-8").strip().split("\n###\n")
    passages = {}
    for b in blocks:
        lines = b.split("\n")
        title = lines[0].strip()
        body = "\n".join(lines[1:]).strip()
        passages[title] = body
    return passages

# Highlight transition words
def highlight(text, words):
    for w in words:
        text = text.replace(w, "**" + w + "**")
    return text

transition_words = {
    "Definition": ["means", "refers to", "is called", "can be defined as"],
    "Chronological": ["first", "next", "after", "finally", "then", "before"],
    "Cause and Effect": ["because", "therefore", "as a result", "due to", "consequently"],
    "Compare and Contrast": ["both", "however", "in contrast", "unlike", "similarly", "on the other hand"]
}

st.title("Pattern Conversion Activity")

st.write("Identify the pattern and convert the passage into another text structure.")

passages = load_passages()
if not passages:
    st.error("passages.txt missing. Add passages and restart.")
    st.stop()

pattern_list = list(passages.keys())

selected = st.selectbox("Choose a passage:", pattern_list)
original = passages[selected]

st.subheader("Original Passage (Highlighted)")
st.markdown(highlight(original, transition_words.get(selected, [])))

target = st.selectbox("Convert to pattern:", pattern_list)

st.write("### Rewrite the passage into the selected pattern")
converted = st.text_area("Your converted passage:", height=180)

if st.button("Save Response"):
    Path("responses.txt").write_text(
        "Original Pattern: " + selected +
        "\nConverted To: " + target +
        "\n\n" + converted,
        encoding="utf-8"
    )
    st.success("Saved to responses.txt!")
