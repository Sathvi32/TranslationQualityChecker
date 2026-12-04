
import os
import requests
from dotenv import load_dotenv

# Load Azure credentials from .env
load_dotenv()

AZURE_KEY = os.getenv("AZURE_TRANSLATOR_KEY")
AZURE_ENDPOINT = os.getenv(
    "AZURE_TRANSLATOR_ENDPOINT",
    "https://api.cognitive.microsofttranslator.com"
)
AZURE_REGION = os.getenv("AZURE_TRANSLATOR_REGION", "global")


def translate_text(text, from_language, to_language):

    if not AZURE_KEY:
        raise ValueError("Azure API key is missing. Check your .env file.")

    if not text.strip():
        raise ValueError("Please enter some text to translate.")

    url = AZURE_ENDPOINT.rstrip("/") + "/translate"

    params = {
        "api-version": "3.0",
        "from": from_language,
        "to": to_language
    }

    headers = {
        "Ocp-Apim-Subscription-Key": AZURE_KEY,
        "Content-Type": "application/json"
    }

    # Global resources do not require a region header.
    if AZURE_REGION.lower() != "global":
        headers["Ocp-Apim-Subscription-Region"] = AZURE_REGION

    body = [{"text": text}]

    response = requests.post(
        url,
        params=params,
        headers=headers,
        json=body,
        timeout=30
    )

    if response.status_code != 200:
        raise RuntimeError(
            f"Azure translation failed: "
            f"{response.status_code} - {response.text}"
        )

    result = response.json()

    return result[0]["translations"][0]["text"]


def translate_english_to_kannada(text):
    return translate_text(text, "en", "kn")


def translate_kannada_to_english(text):
    return translate_text(text, "kn", "en")
