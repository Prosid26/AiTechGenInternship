# ATG Language Translator

A modern, responsive language translation web application built with Flask, Tailwind CSS, and Google Translate API.

## Features

- **Real-time Translation**: Translate text between 100+ languages using Google Translate
- **Auto-detect Source Language**: Automatically detect the source language
- **Modern Dark Mode UI**: Beautiful, responsive interface with Tailwind CSS
- **Text-to-Speech**: Listen to translations using browser's Speech Synthesis API
- **Copy to Clipboard**: One-click copy with visual confirmation
- **Character Counter**: Track input length with visual warnings
- **Swap Languages**: Quickly swap source and target languages
- **Keyboard Shortcuts**: Ctrl+Enter to translate, Escape to close dropdowns
- **Toast Notifications**: User-friendly feedback for all actions
- **Production Ready**: Configured for Render deployment with Gunicorn

## Tech Stack

- **Backend**: Python, Flask, Gunicorn
- **Translation**: `deep-translator` (GoogleTranslator)
- **Frontend**: HTML, Tailwind CSS (CDN), Vanilla JavaScript
- **Deployment**: Render.com

## Project Structure

```
ATG_LanguageTranslator/
├── app.py                 # Flask application
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html        # Main HTML template
└── README.md             # This file
```

## Local Development Setup

### Prerequisites

- Python 3.9+
- pip (Python package manager)
- Virtual environment (recommended)

### Installation

1. **Clone/Navigate to the project directory**
   ```bash
   cd ATG_LanguageTranslator
   ```

2. **Create and activate a virtual environment**
   ```bash
   # Windows (PowerShell)
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   
   # Windows (Command Prompt)
   python -m venv venv
   .\venv\Scripts\activate.bat
   
   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the development server**
   ```bash
   python app.py
   ```

5. **Open in browser**
   Navigate to `http://localhost:5000`

### Verify Endpoints

- **GET /** - Main page with language dropdowns
- **POST /translate** - Translation API endpoint
  ```bash
  curl -X POST http://localhost:5000/translate \
    -H "Content-Type: application/json" \
    -d '{"text": "Hello world", "source": "auto", "target": "hi"}'
  ```

## Render Deployment

### Option 1: Deploy via Render Dashboard (Recommended)

1. **Push to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/ATG_LanguageTranslator.git
   git push -u origin main
   ```

2. **Create Render Web Service**
   - Go to [Render Dashboard](https://dashboard.render.com)
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Configure:
     - **Name**: `atg-language-translator` (or your preferred name)
     - **Region**: Choose closest to your users
     - **Branch**: `main`
     - **Root Directory**: `ATG_LanguageTranslator` (if repo has multiple projects)
     - **Runtime**: `Python 3`
     - **Build Command**: `pip install -r requirements.txt`
     - **Start Command**: `gunicorn app:app`
     - **Instance Type**: Free (or paid for better performance)

3. **Deploy**
   - Click "Create Web Service"
   - Wait for build and deploy to complete
   - Your app will be available at `https://your-app-name.onrender.com`

### Option 2: Deploy via render.yaml (Infrastructure as Code)

Create a `render.yaml` file in the project root:

```yaml
services:
  - type: web
    name: atg-language-translator
    runtime: python
    repo: https://github.com/YOUR_USERNAME/ATG_LanguageTranslator.git
    branch: main
    rootDir: ATG_LanguageTranslator
    buildCommand: pip install -r requirements.txt
    startCommand: gunicorn app:app
    envVars:
      - key: PYTHON_VERSION
        value: 3.11.0
    autoDeploy: true
```

Then push to GitHub and Render will auto-detect and deploy.

### Environment Variables (Optional)

No environment variables are required for basic functionality. The app uses the free Google Translate API via `deep-translator`.

## API Reference

### POST /translate

Translate text from source to target language.

**Request Body:**
```json
{
  "text": "Text to translate",
  "source": "auto",     // Source language code (optional, default: "auto")
  "target": "en"        // Target language code (required)
}
```

**Response (Success):**
```json
{
  "translated_text": "Translated text"
}
```

**Response (Error):**
```json
{
  "error": "Error message"
}
```

**Status Codes:**
- `200` - Success
- `400` - Invalid request (missing text, invalid JSON)
- `500` - Translation service error

## Supported Languages

The app dynamically loads all languages supported by Google Translate. Common codes include:

| Code | Language |
|------|----------|
| `auto` | Auto Detect |
| `en` | English |
| `hi` | Hindi |
| `es` | Spanish |
| `fr` | French |
| `de` | German |
| `zh` | Chinese (Simplified) |
| `ja` | Japanese |
| `ko` | Korean |
| `ar` | Arabic |
| `ru` | Russian |
| `pt` | Portuguese |
| `it` | Italian |
| `tr` | Turkish |
| `nl` | Dutch |
| `pl` | Polish |

## Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl/Cmd + Enter` | Translate |
| `Escape` | Close language dropdowns |

## Browser Support

- Chrome 80+
- Firefox 75+
- Safari 14+
- Edge 80+

Speech Synthesis API requires HTTPS (works on localhost and Render).

## Troubleshooting

### Translation fails
- Check internet connection (required for Google Translate)
- Verify the target language code is valid
- Check Render logs for errors

### Speech doesn't work
- Ensure you're on HTTPS (Render provides this automatically)
- Some browsers require user interaction before allowing speech
- Check browser console for errors

### Build fails on Render
- Ensure `requirements.txt` has correct versions
- Check Python version compatibility (3.9+ recommended)
- View build logs in Render dashboard

## License

MIT License - Feel free to use and modify for your projects.

## Credits

- [Flask](https://flask.palletsprojects.com/)
- [Tailwind CSS](https://tailwindcss.com/)
- [deep-translator](https://github.com/nidhaloff/deep-translator)
- [Google Translate](https://translate.google.com/)