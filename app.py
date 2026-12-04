
import streamlit as st

from translator import (
    translate_english_to_kannada,
    translate_kannada_to_english
)

from quality_checker import analyze_translation


# Page configuration
st.set_page_config(
    page_title="Translation Quality Checker",
    page_icon="🌐",
    layout="centered"
)

# Application heading
st.title("🌐 Translation Quality Checker")

st.write(
    "Check translation quality using Azure AI Translator "
    "and back-translation comparison."
)

st.divider()

# Input section
st.subheader("Enter Your English Sentence")

original_text = st.text_area(
    "Original English Text",
    placeholder="Example: I am going to college tomorrow.",
    height=120
)

# Language selection
target_language = st.selectbox(
    "Select Target Language",
    ["Kannada"]
)

# Translate button
if st.button("Check Translation Quality", type="primary"):

    if not original_text.strip():
        st.warning("Please enter an English sentence.")

    else:
        try:
            with st.spinner("Translating your sentence..."):

                # English to Kannada
                kannada_text = translate_english_to_kannada(
                    original_text
                )

                # Kannada back to English
                back_translation = translate_kannada_to_english(
                    kannada_text
                )

                # Quality analysis
                analysis = analyze_translation(
                    original_text,
                    back_translation
                )

            st.success("Translation completed successfully!")

            st.divider()

            st.subheader("Translation Results")

            st.markdown("### 1. Original English")
            st.write(original_text)

            st.markdown("### 2. Kannada Translation")
            st.write(kannada_text)

            st.markdown("### 3. Back Translation")
            st.write(back_translation)

            st.divider()

            st.subheader("Translation Quality Report")

            score = analysis["score"]
            label = analysis["label"]

            st.metric(
                "Text Similarity Score",
                f"{score}%"
            )

            st.progress(int(score))

            st.info(f"Quality Category: {label}")

            st.caption(
                "Note: This score measures textual similarity. "
                "It does not guarantee semantic equivalence."
            )

        except Exception as error:
            st.error(f"An error occurred: {error}")

st.divider()

st.caption(
    "Developed by B. Sathvika | USN: 1NZ24CS031"
)
