import os
from flask import Flask, render_template, request, jsonify
from deep_translator import GoogleTranslator

app = Flask(__name__)


@app.route('/')
def index():
    """Render the main page with supported languages."""
    try:
        languages = GoogleTranslator().get_supported_languages(as_dict=True)
    except Exception:
        # Fallback languages if API fails
        languages = {
            'auto': 'Auto Detect',
            'en': 'English',
            'hi': 'Hindi',
            'es': 'Spanish',
            'fr': 'French',
            'de': 'German',
            'zh': 'Chinese',
            'ja': 'Japanese',
            'ko': 'Korean',
            'ar': 'Arabic',
            'ru': 'Russian',
            'pt': 'Portuguese',
            'it': 'Italian',
            'tr': 'Turkish',
            'nl': 'Dutch',
            'pl': 'Polish',
            'sv': 'Swedish',
            'da': 'Danish',
            'no': 'Norwegian',
            'fi': 'Finnish',
        }
    return render_template('index.html', languages=languages)


@app.route('/translate', methods=['POST'])
def translate():
    """Translate text using Google Translator."""
    data = request.get_json()

    if not data:
        return jsonify({'error': 'Invalid JSON payload'}), 400

    text = data.get('text', '').strip()
    source = data.get('source', 'auto')
    target = data.get('target', 'en')

    # Validate input
    if not text:
        return jsonify({'error': 'Text to translate cannot be empty'}), 400

    if not target:
        return jsonify({'error': 'Target language is required'}), 400

    try:
        translator = GoogleTranslator(source=source, target=target)
        translated_text = translator.translate(text)

        if translated_text is None:
            return jsonify({'error': 'Translation failed'}), 500

        return jsonify({'translated_text': translated_text})

    except Exception as e:
        return jsonify({'error': f'Translation error: {str(e)}'}), 500


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)