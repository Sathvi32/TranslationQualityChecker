
from rapidfuzz import fuzz


def calculate_similarity(original_text, back_translated_text):
    """
    Calculate textual similarity between the original
    and back-translated sentences.
    """

    if not original_text.strip() or not back_translated_text.strip():
        return 0

    score = fuzz.ratio(
        original_text.lower().strip(),
        back_translated_text.lower().strip()
    )

    return round(score, 2)


def get_quality_label(score):

    if score >= 85:
        return "High Similarity"

    elif score >= 60:
        return "Moderate Similarity"

    else:
        return "Low Similarity"


def analyze_translation(original_text, back_translated_text):

    score = calculate_similarity(
        original_text,
        back_translated_text
    )

    label = get_quality_label(score)

    return {
        "score": score,
        "label": label
    }
