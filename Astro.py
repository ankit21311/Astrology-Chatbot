<<<<<<< HEAD
"""
astrology_chatbot.py
AI-only mode: Ask Gemini to behave as an AI astrologer and produce a structured natal-style reading.
Requires: pip install google-generativeai
Set GEMINI_API_KEY env var before running.

Caveat: This uses Gemini to *interpret* natal info; it does not compute precise astronomical
planetary positions. For mathematically correct natal charts use an ephemeris (pyswisseph/flatlib)
and then feed those placements to Gemini (see notes at the end).
"""

import os
import json
from datetime import datetime
import textwrap

# SDK import (based on Google quickstart)
import google.generativeai as genai
  # package name in many quickstarts
# If your env uses a different package name, change accordingly.

# Configure API key directly
API_KEY = "AIzaSyCBud0hZ1NYFZJFZwaMbNZMLTUcwIBXxow"
if not API_KEY:
    raise RuntimeError("Set GEMINI_API_KEY environment variable with your Gemini API key.")
genai.configure(api_key=API_KEY)


def list_available_models():
    """List available models for debugging purposes"""
    try:
        models = genai.list_models()
        print("Available models:")
        for model in models:
            print(f"- {model.name}")
    except Exception as e:
        print(f"Error listing models: {e}")


def build_prompt(name, dob_iso, time_str, place_of_birth, tone="warm and compassionate"):
    """
    Build a system + user prompt for Gemini.
    We'll ask Gemini to produce both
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


def call_gemini(system_msg, user_msg, model="models/gemini-2.5-flash"):
    """
    Call Gemini with system + user messages. Using available model.
    """
    try:
        # Create the model instance
        model_instance = genai.GenerativeModel(model)
        
        # Combine system and user messages
        full_prompt = f"{system_msg}\n\n{user_msg}"
        
        # Generate response
        response = model_instance.generate_content(
            full_prompt,
            generation_config=genai.types.GenerationConfig(
                max_output_tokens=800,
                temperature=0.6
            )
        )
        
        return response.text
    except Exception as e:
        if "not found" in str(e).lower():
            print(f"Model '{model}' not found. Let me try with different models...")
            # Try alternative models from the available list
            alternative_models = [
                "models/gemini-2.5-pro", 
                "models/gemini-2.0-flash", 
                "models/gemini-flash-latest",
                "models/gemini-pro-latest"
            ]
            for alt_model in alternative_models:
                try:
                    print(f"Trying model: {alt_model}")
                    model_instance = genai.GenerativeModel(alt_model)
                    full_prompt = f"{system_msg}\n\n{user_msg}"
                    response = model_instance.generate_content(
                        full_prompt,
                        generation_config=genai.types.GenerationConfig(
                            max_output_tokens=800,
                            temperature=0.6
                        )
                    )
                    return response.text
                except Exception as alt_e:
                    print(f"Model {alt_model} failed: {alt_e}")
                    continue
            
            # If all models fail, list available models
            print("\nListing available models:")
            list_available_models()
            raise Exception(f"All model attempts failed. Original error: {e}")
        else:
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


if __name__ == "__main__":
    run_interactive()
=======
"""
astrology_chatbot.py
AI-only mode: Ask Gemini to behave as an AI astrologer and produce a structured natal-style reading.
Requires: pip install google-generativeai
Set GEMINI_API_KEY env var before running.

Caveat: This uses Gemini to *interpret* natal info; it does not compute precise astronomical
planetary positions. For mathematically correct natal charts use an ephemeris (pyswisseph/flatlib)
and then feed those placements to Gemini (see notes at the end).
"""

import os
import json
from datetime import datetime
import textwrap

# SDK import (based on Google quickstart)
import google.generativeai as genai
  # package name in many quickstarts
# If your env uses a different package name, change accordingly.

# Configure API key directly
API_KEY = "AIzaSyCBud0hZ1NYFZJFZwaMbNZMLTUcwIBXxow"
if not API_KEY:
    raise RuntimeError("Set GEMINI_API_KEY environment variable with your Gemini API key.")
genai.configure(api_key=API_KEY)


def list_available_models():
    """List available models for debugging purposes"""
    try:
        models = genai.list_models()
        print("Available models:")
        for model in models:
            print(f"- {model.name}")
    except Exception as e:
        print(f"Error listing models: {e}")


def build_prompt(name, dob_iso, time_str, place_of_birth, tone="warm and compassionate"):
    """
    Build a system + user prompt for Gemini.
    We'll ask Gemini to produce both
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


def call_gemini(system_msg, user_msg, model="models/gemini-2.5-flash"):
    """
    Call Gemini with system + user messages. Using available model.
    """
    try:
        # Create the model instance
        model_instance = genai.GenerativeModel(model)
        
        # Combine system and user messages
        full_prompt = f"{system_msg}\n\n{user_msg}"
        
        # Generate response
        response = model_instance.generate_content(
            full_prompt,
            generation_config=genai.types.GenerationConfig(
                max_output_tokens=800,
                temperature=0.6
            )
        )
        
        return response.text
    except Exception as e:
        if "not found" in str(e).lower():
            print(f"Model '{model}' not found. Let me try with different models...")
            # Try alternative models from the available list
            alternative_models = [
                "models/gemini-2.5-pro", 
                "models/gemini-2.0-flash", 
                "models/gemini-flash-latest",
                "models/gemini-pro-latest"
            ]
            for alt_model in alternative_models:
                try:
                    print(f"Trying model: {alt_model}")
                    model_instance = genai.GenerativeModel(alt_model)
                    full_prompt = f"{system_msg}\n\n{user_msg}"
                    response = model_instance.generate_content(
                        full_prompt,
                        generation_config=genai.types.GenerationConfig(
                            max_output_tokens=800,
                            temperature=0.6
                        )
                    )
                    return response.text
                except Exception as alt_e:
                    print(f"Model {alt_model} failed: {alt_e}")
                    continue
            
            # If all models fail, list available models
            print("\nListing available models:")
            list_available_models()
            raise Exception(f"All model attempts failed. Original error: {e}")
        else:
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


if __name__ == "__main__":
    run_interactive()
>>>>>>> 3948e7f591193f4e9cfb0cef28dcffd685b6357a
