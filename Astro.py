"""
astrology_chatbot.py
AI-only mode: Ask Gemini to behave as an AI astrologer and produce a structured natal-style reading.
Requires: pip install google-genai

Caveat: This uses Gemini to *interpret* natal info; it does not compute precise astronomical
planetary positions. For mathematically correct natal charts use an ephemeris (pyswisseph/flatlib)
and then feed those placements to Gemini.
"""

import os
import json
from datetime import datetime
import textwrap
from google import genai
from google.genai import types

# Configure API key
API_KEY = "AIzaSyCx3HacEJqUA2WVbEK3caOIXaP82_7RArg"
if not API_KEY:
    raise RuntimeError("API key not configured.")
client = genai.Client(api_key=API_KEY)


def chat_with_llama(prompt, max_tokens=800):
    """Generate response using TinyLlama model."""
    # Format the prompt for chat
    formatted_prompt = f"<|system|>\nYou are a helpful AI assistant.</s>\n<|user|>\n{prompt}</s>\n<|assistant|>\n"
    
    inputs = tokenizer(formatted_prompt, return_tensors="pt").to(model.device)
    outputs = model.generate(
        **inputs,
        max_new_tokens=max_tokens,
        do_sample=True,
        temperature=0.7,
        top_p=0.9,
        pad_token_id=tokenizer.eos_token_id
    )
    response = tokenizer.decode(outputs[0], skip_special_tokens=True)
    
    # Extract only the assistant's response
    if "<|assistant|>" in response:
        response = response.split("<|assistant|>")[-1].strip()
    
    return response


def build_prompt(name, dob_iso, time_str, place_of_birth, tone="warm and compassionate"):
    """
    Build a system + user prompt for TinyLlama.
    We'll ask the model to produce both
     - a human-friendly narrative, and
     - a compact JSON with key fields (sun_sign, moon_sign, ascendant, strengths, challenges, career, recommended_gems, short_affirmation).
    """
    system_msg = (
        "You are an expert astrologer with calm, empathic, and clear style. "
        "You produce natal-style interpretations rooted in conventional Western astrology (sun/moon/ascendant, elemental balance, major themes). "
        "When asked, produce both a concise narrative and a strict JSON object with specified keys. "
        "If the user hasn't provided a time or place and precise calculation is needed, state what is missing and give a best-effort reading based on available data."
    )

    # The template instructs exact JSON format to make parsing reliable.
    user_msg = textwrap.dedent(f"""
    Patient info:
    - Name: {name}
    - Date of birth (ISO YYYY-MM-DD): {dob_iso}
    - Time of birth (local, 24h) : {time_str or 'unknown'}
    - Place of birth: {place_of_birth or 'unknown'}

    TASK:
    1) Identify/guess the likely Sun sign from the date of birth and include it in the JSON.
    2) If time/place are provided, attempt to estimate Ascendant (rising) in qualitative terms; if time/place missing, say so.
    3) Produce a warm, 3-paragraph natal reading (tone: {tone}) focused on personality, relationships, career, and growth.
    4) Provide a short list of 2-3 strengths, 2-3 challenges, a concise career suggestion, and a gem/stone suggestion (non-medical).
    5) Output a JSON object (valid JSON) with these exact keys: sun_sign, moon_sign, ascendant, strengths (array), challenges (array), career_suggestion, recommended_gems (array), short_affirmation.
       After the JSON, print the human-friendly narrative.

    IMPORTANT: Return the JSON first, on its own lines, then a separator line `---` then the narrative.

    Example JSON (must follow structure, replace example values):
    {{
      "sun_sign": "Gemini",
      "moon_sign": "unknown",
      "ascendant": "unknown",
      "strengths": ["curious","adaptable"],
      "challenges": ["scattered attention","restlessness"],
      "career_suggestion": "writer, communicator, educator",
      "recommended_gems": ["citrine","agni-mantha"], 
      "short_affirmation": "I learn and adapt with clarity and calm."
    }}
    """)

    return system_msg, user_msg


def call_gemini(system_msg, user_msg):
    """
    Call Gemini with system + user messages.
    """
    try:
        # Combine system and user messages
        full_prompt = f"{system_msg}\n\n{user_msg}"
        
        # Generate response using new API with models/gemini-2.5-flash
        response = client.models.generate_content(
            model="models/gemini-2.5-flash",
            contents=full_prompt
        )
        
        return response.text
    except Exception as e:
        print(f"Error calling Gemini: {e}")
        raise e


def parse_output(text):
    """
    Expect JSON first, then '---', then narrative.
    Attempt to extract the JSON block reliably and parse it.
    """
    if '---' in text:
        json_part, narrative = text.split('---', 1)
    else:
        # fallback: try extracting first {...} block
        start = text.find('{')
        end = text.rfind('}') + 1
        if start != -1 and end != -1:
            json_part = text[start:end]
            narrative = text[end:]
        else:
            raise ValueError("Could not locate JSON in Gemini response.")

    # Clean up json_part - remove markdown code blocks if present
    json_part = json_part.strip()
    if json_part.startswith('```json'):
        json_part = json_part[7:]  # Remove ```json
    if json_part.startswith('```'):
        json_part = json_part[3:]   # Remove ```
    if json_part.endswith('```'):
        json_part = json_part[:-3]  # Remove closing ```
    
    json_part = json_part.strip()

    # Clean up json_part and parse
    try:
        parsed = json.loads(json_part)
    except json.JSONDecodeError:
        # try some heuristic fixes (replace single quotes)
        try:
            fixed = json_part.replace("'", '"')
            parsed = json.loads(fixed)
        except Exception as e:
            raise ValueError("Failed to parse JSON from response: " + str(e))

    return parsed, narrative.strip()


def run_interactive():
    print("=== AI Astrologer (Gemini) ===")
    name = input("Name: ").strip() or "Anonymous"
    dob = input("Date of birth (YYYY-MM-DD): ").strip()
    # basic validation
    try:
        dob_iso = datetime.fromisoformat(dob).date().isoformat()
    except Exception:
        print("Invalid date. Use YYYY-MM-DD.")
        return

    time_of_birth = input("Time of birth (HH:MM, 24h) or leave blank: ").strip()
    place_of_birth = input("Place of birth (City, Country) or leave blank: ").strip()

    system_msg, user_msg = build_prompt(name, dob_iso, time_of_birth, place_of_birth)
    print("\nSending prompt to Gemini... (this may take a few seconds)\n")
    raw = call_gemini(system_msg, user_msg)
    # print raw for debugging:
    # print("RAW RESPONSE:\n", raw)

    try:
        parsed_json, narrative = parse_output(raw)
    except Exception as e:
        print("Error parsing model output:", e)
        print("Model output was:\n", raw)
        return

    # Pretty print final report
    print("\n=== Structured JSON ===")
    print(json.dumps(parsed_json, indent=2, ensure_ascii=False))

    print("\n=== Narrative ===\n")
    print(narrative)


if __name__ == "__main__\":
    run_interactive()