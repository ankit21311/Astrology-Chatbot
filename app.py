"""
Flask Web Application for AI Astrologer
Beautiful, responsive web interface for the astrology chatbot
"""

from flask import Flask, render_template, request, jsonify
import os
import json
from datetime import datetime
import textwrap
import google.generativeai as genai

app = Flask(__name__)

# Configure API key
API_KEY = "AIzaSyCBud0hZ1NYFZJFZwaMbNZMLTUcwIBXxow"
genai.configure(api_key=API_KEY)

def build_prompt(name, dob_iso, time_str, place_of_birth, language="english", tone="warm and compassionate"):
    """Build a system + user prompt for Gemini."""
    if language.lower() == "hindi":
        system_msg = (
            "आप एक विशेषज्ञ ज्योतिषी हैं जो शांत, सहानुभूतिपूर्ण और स्पष्ट शैली रखते हैं। "
            "आप पारंपरिक पश्चिमी ज्योतिष (सूर्य/चंद्र/लग्न, तत्वों का संतुलन, मुख्य विषय) में निहित जन्म-शैली की व्याख्या प्रस्तुत करते हैं। "
            "जब पूछा जाए, तो एक संक्षिप्त कथा और निर्दिष्ट कुंजियों के साथ एक सख्त JSON ऑब्जेक्ट दोनों प्रस्तुत करें। "
            "यदि उपयोगकर्ता ने समय या स्थान प्रदान नहीं किया है और सटीक गणना की आवश्यकता है, तो बताएं कि क्या गुम है और उपलब्ध डेटा के आधार पर सर्वोत्तम प्रयास पढ़ना दें। "
            "सभी JSON keys अंग्रेजी में रखें लेकिन values हिंदी में दें।"
        )
    else:
        system_msg = (
            "You are an expert astrologer with calm, empathic, and clear style. "
            "You produce natal-style interpretations rooted in conventional Western astrology (sun/moon/ascendant, elemental balance, major themes). "
            "When asked, produce both a concise narrative and a strict JSON object with specified keys. "
            "If the user hasn't provided a time or place and precise calculation is needed, state what is missing and give a best-effort reading based on available data."
        )

    if language.lower() == "hindi":
        user_msg = textwrap.dedent(f"""
        व्यक्ति की जानकारी:
        - नाम: {name}
        - जन्म तिथि (ISO YYYY-MM-DD): {dob_iso}
        - जन्म समय (स्थानीय, 24h): {time_str or 'अज्ञात'}
        - जन्म स्थान: {place_of_birth or 'अज्ञात'}

        कार्य:
        1) जन्म तिथि से संभावित सूर्य राशि की पहचान करें और इसे JSON में शामिल करें।
        2) यदि समय/स्थान प्रदान किया गया है, तो गुणात्मक शब्दों में लग्न (राइजिंग) का अनुमान लगाने का प्रयास करें; यदि समय/स्थान गुम है, तो बताएं।
        3) व्यक्तित्व, रिश्ते, करियर और विकास पर केंद्रित एक गर्म, 3-पैराग्राफ जन्म पढ़ना प्रस्तुत करें (स्वर: {tone})।
        4) 2-3 ताकतों, 2-3 चुनौतियों, एक संक्षिप्त करियर सुझाव, और एक रत्न/पत्थर सुझाव (गैर-चिकित्सा) की एक संक्षिप्त सूची प्रदान करें।
        5) इन सटीक कुंजियों के साथ एक JSON ऑब्जेक्ट (वैध JSON) आउटपुट करें: sun_sign, moon_sign, ascendant, strengths (array), challenges (array), career_suggestion, recommended_gems (array), short_affirmation।
           JSON के बाद, एक विभाजक रेखा `---` प्रिंट करें फिर कथा।

        महत्वपूर्ण: पहले JSON वापस करें, अपनी स्वयं की लाइनों पर, फिर एक विभाजक रेखा `---` फिर कथा।
        सभी JSON values हिंदी में होनी चाहिए।

        उदाहरण JSON (संरचना का पालन करना चाहिए, उदाहरण मानों को बदलें):
        {{
          "sun_sign": "मिथुन",
          "moon_sign": "अज्ञात",
          "ascendant": "अज्ञात",
          "strengths": ["जिज्ञासु","अनुकूलनीय"],
          "challenges": ["बिखरा हुआ ध्यान","बेचैनी"],
          "career_suggestion": "लेखक, संचारक, शिक्षक",
          "recommended_gems": ["सिट्रिन","अग्नि-मंथ"], 
          "short_affirmation": "मैं स्पष्टता और शांति के साथ सीखता और अनुकूलित करता हूं।"
        }}
        """)
    else:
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
           After the JSON, print a separator line `---` then the narrative.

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

def build_chat_prompt(user_question, user_data, language="english"):
    """Build a conversational prompt for follow-up questions."""
    if language.lower() == "hindi":
        system_msg = (
            "आप एक विशेषज्ञ ज्योतिषी हैं जो व्यक्तिगत बातचीत करते हैं। "
            "आपने पहले से ही उपयोगकर्ता का जन्म चार्ट विश्लेषण प्रदान किया है। "
            "अब वे अपनी राशिफल, जीवन, करियर, रिश्ते, या अन्य ज्योतिषीय विषयों के बारे में प्रश्न पूछ रहे हैं। "
            "गर्मजोशी से, व्यक्तिगत रूप से और सहायक तरीके से उत्तर दें। "
            "उनके जन्म विवरण और पिछले पाठ के संदर्भ का उपयोग करें।"
        )
        
        user_context = f"""
        उपयोगकर्ता की जानकारी:
        - नाम: {user_data.get('name', 'अज्ञात')}
        - जन्म तिथि: {user_data.get('dob', 'अज्ञात')}
        - जन्म समय: {user_data.get('time_of_birth', 'अज्ञात')}
        - जन्म स्थान: {user_data.get('place_of_birth', 'अज्ञात')}
        - सूर्य राशि: {user_data.get('sun_sign', 'अज्ञात')}
        
        उपयोगकर्ता का प्रश्न: {user_question}
        
        कृपया हिंदी में एक व्यक्तिगत, सहायक उत्तर दें।
        """
    else:
        system_msg = (
            "You are an expert astrologer having a personal conversation. "
            "You have already provided the user's birth chart analysis. "
            "Now they are asking follow-up questions about their horoscope, life, career, relationships, or other astrological topics. "
            "Respond warmly, personally, and helpfully. "
            "Use the context of their birth details and previous reading."
        )
        
        user_context = f"""
        User Information:
        - Name: {user_data.get('name', 'Unknown')}
        - Date of Birth: {user_data.get('dob', 'Unknown')}
        - Time of Birth: {user_data.get('time_of_birth', 'Unknown')}
        - Place of Birth: {user_data.get('place_of_birth', 'Unknown')}
        - Sun Sign: {user_data.get('sun_sign', 'Unknown')}
        
        User's Question: {user_question}
        
        Please provide a personal, helpful response in English.
        """
    
    return system_msg, user_context

def call_gemini(system_msg, user_msg, model="models/gemini-2.5-flash"):
    """Call Gemini with system + user messages."""
    try:
        model_instance = genai.GenerativeModel(model)
        full_prompt = f"{system_msg}\n\n{user_msg}"
        
        response = model_instance.generate_content(
            full_prompt,
            generation_config=genai.types.GenerationConfig(
                max_output_tokens=1000,
                temperature=0.6
            )
        )
        
        return response.text
    except Exception as e:
        alternative_models = [
            "models/gemini-2.5-pro", 
            "models/gemini-2.0-flash", 
            "models/gemini-flash-latest"
        ]
        for alt_model in alternative_models:
            try:
                model_instance = genai.GenerativeModel(alt_model)
                full_prompt = f"{system_msg}\n\n{user_msg}"
                response = model_instance.generate_content(
                    full_prompt,
                    generation_config=genai.types.GenerationConfig(
                        max_output_tokens=1000,
                        temperature=0.6
                    )
                )
                return response.text
            except Exception:
                continue
        raise e

def parse_output(text):
    """Parse JSON and narrative from Gemini response."""
    if '---' in text:
        json_part, narrative = text.split('---', 1)
    else:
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
        json_part = json_part[7:]
    if json_part.startswith('```'):
        json_part = json_part[3:]
    if json_part.endswith('```'):
        json_part = json_part[:-3]
    
    json_part = json_part.strip()

    try:
        parsed = json.loads(json_part)
    except json.JSONDecodeError:
        try:
            fixed = json_part.replace("'", '"')
            parsed = json.loads(fixed)
        except Exception as e:
            raise ValueError("Failed to parse JSON from response: " + str(e))

    return parsed, narrative.strip()

@app.route('/')
def index():
    """Main page with the astrology form."""
    return render_template('index.html')

@app.route('/about')
def about():
    """About page."""
    return render_template('about.html')

@app.route('/contact')
def contact():
    """Contact page."""
    return render_template('contact.html')

@app.route('/api/reading', methods=['POST'])
def get_reading():
    """API endpoint to get astrological reading."""
    try:
        data = request.json
        name = data.get('name', 'Anonymous')
        dob = data.get('dob')
        time_of_birth = data.get('time_of_birth', '')
        place_of_birth = data.get('place_of_birth', '')
        
        # Validate date
        try:
            dob_iso = datetime.fromisoformat(dob).date().isoformat()
        except Exception:
            return jsonify({'error': 'Invalid date format. Use YYYY-MM-DD.'}), 400
        
        # Get language preference
        language = data.get('language', 'english')
        
        # Generate reading
        system_msg, user_msg = build_prompt(name, dob_iso, time_of_birth, place_of_birth, language)
        raw_response = call_gemini(system_msg, user_msg)
        parsed_json, narrative = parse_output(raw_response)
        
        return jsonify({
            'success': True,
            'data': parsed_json,
            'narrative': narrative
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/chat', methods=['POST'])
def chat_conversation():
    """API endpoint for follow-up chat conversations."""
    try:
        data = request.json
        user_question = data.get('question', '')
        user_data = data.get('user_data', {})
        language = data.get('language', 'english')
        
        if not user_question:
            return jsonify({'error': 'Please provide a question.'}), 400
        
        # Generate conversational response
        system_msg, user_context = build_chat_prompt(user_question, user_data, language)
        response = call_gemini(system_msg, user_context)
        
        return jsonify({
            'success': True,
            'response': response
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)