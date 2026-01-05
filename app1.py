# app.py
import streamlit as st
from collections import Counter

# Page setup
st.set_page_config(page_title="Word Sorter", page_icon="📝", layout="centered")

# Title and signature
st.title("Word Sorter by Letter Count")
st.markdown('<small>For team TW</small>', unsafe_allow_html=True)

# Instructions
st.markdown(
    "Enter your words below, **one word per line**. "
    "Duplicates are removed ignoring spaces, letter counts are calculated, "
    "and the most repeated answers are highlighted."
)

# Text area input
user_input = st.text_area("Enter words (one per line):", height=200)

if st.button("Sort Words"):
    if not user_input.strip():
        st.warning("Please enter at least one word.")
    else:
        # -----------------------------------
        # STEP 1: Normalize input
        # -----------------------------------
        raw_words = [
            line.strip().upper()
            for line in user_input.splitlines()
            if line.strip()
        ]

        # Remove spaces for comparison/counting
        normalized_words = [word.replace(" ", "") for word in raw_words]

        # Frequency count
        freq = Counter(normalized_words)

        # -----------------------------------
        # STEP 2: BEST ANSWERS (Top 5 repeated)
        # -----------------------------------
        top_five = freq.most_common(5)

        # Group best answers by letter count (for formatted output)
        best_grouped = {}
        for word, _ in top_five:
            best_grouped.setdefault(len(word), []).append(word)

        # -----------------------------------
        # FORMATTED BEST ANSWERS (NO COUNTS)
        # -----------------------------------
        st.markdown("## Best Answers")

        best_lines = []
        for length in sorted(best_grouped.keys(), reverse=True):
            words_str = ", ".join(best_grouped[length])
            best_lines.append(f"{length} Letters - {words_str}")

        st.text("\n".join(best_lines))

        # -----------------------------------
        # STEP 3: MAIN SORTED TABLE
        # -----------------------------------
        unique_words = list(dict.fromkeys(normalized_words))

        grouped = {}
        for word in unique_words:
            grouped.setdefault(len(word), []).append(word)

        st.markdown("## Sorted Words Table (Copy-friendly)")

        markdown_table = "| Letter Count | Potential Answer(s) |\n"
        markdown_table += "|--------------|-------------------|\n"

        for length in sorted(grouped.keys()):
            markdown_table += (
                f"| **{length} Letters** | {', '.join(grouped[length])} |\n"
            )

        st.markdown(markdown_table)

        # -----------------------------------
        # BEST ANSWERS TABLE (WITH COUNTS)
        # -----------------------------------
        st.markdown("## Best Answers (with Appearance Count)")

        count_table = "| Word | Letter Count | Appearances |\n"
        count_table += "|------|-------------:|------------:|\n"

        for word, count in top_five:
            count_table += f"| {word} | {len(word)} | {count} |\n"

        st.markdown(count_table)
