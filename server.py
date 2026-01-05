import os
import urllib.request
import urllib.parse
import json
from flask import Flask, request, jsonify, send_from_directory

app = Flask(__name__)

def load_api_key():
    """Loads API key from config.json."""
    try:
        with open('config.json', 'r') as f:
            config = json.load(f)
            return config.get('api_key')
    except FileNotFoundError:
        return None

API_KEY = load_api_key()
if not API_KEY:
    print("\n" + "="*50)
    print("WARNING: API Key not found in config.json.")
    print("Chat functionality will be disabled.")
    print("Please run 'python setup.py' first to set your API key.")
    print("="*50 + "\n")

# Route for the main page
@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

# Route for other static files (js, css, etc.)
@app.route('/<path:path>')
def static_files(path):
    return send_from_directory('.', path)

# Route to proxy Yahoo Finance chart API requests
@app.route("/api/chart")
def chart_proxy():
    symbol = request.args.get("symbol")
    period1 = request.args.get("period1")
    period2 = request.args.get("period2")

    if not all([symbol, period1, period2]):
        return jsonify({"error": "Missing required query parameters"}), 400

    encoded_symbol = urllib.parse.quote(symbol)
    yahoo_url = f"https://query1.finance.yahoo.com/v8/finance/chart/{encoded_symbol}?period1={period1}&period2={period2}&interval=1d"
    
    try:
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}
        req = urllib.request.Request(yahoo_url, headers=headers)

        with urllib.request.urlopen(req) as response:
            data = response.read()
            return data, response.status, {'Content-Type': response.headers['Content-Type']}

    except urllib.error.HTTPError as e:
        return jsonify({"error": f"Failed to fetch from Yahoo Finance: {e}"}), e.code
    except Exception as e:
        return jsonify({"error": f"An unexpected error occurred: {e}"}), 500

# Route for the AI chat
@app.route('/chat', methods=['POST'])
def chat():
    if not API_KEY:
        return jsonify({"error": "API Key not found. Please run 'python setup.py' to configure it."}), 503

    data = request.get_json()
    user_message = data.get("message")

    if not user_message:
        return jsonify({"error": "Message cannot be empty."}), 400

    try:
        # Construct the request for Google's REST API
        api_url = f"https://generativelanguage.googleapis.com/v1/models/gemini-2.5-flash:generateContent?key={API_KEY}"
        
        prompt = f"""
        You are a helpful assistant for a stock analysis web application. 
        The user is looking at stock charts and has the following question:
        '{user_message}'
        Provide a concise and helpful response.
        """

        payload = {
            "contents": [{
                "parts": [{"text": prompt}]
            }]
        }
        
        req_body = json.dumps(payload).encode('utf-8')
        req_headers = {'Content-Type': 'application/json'}
        
        # Make the POST request to the Gemini API
        api_req = urllib.request.Request(api_url, data=req_body, headers=req_headers, method='POST')
        
        with urllib.request.urlopen(api_req) as api_response:
            response_data = json.loads(api_response.read().decode('utf-8'))
            
            # Extract the text from the response
            # Note: The response structure can vary, so we add checks
            if 'candidates' in response_data and response_data['candidates']:
                content = response_data['candidates'][0].get('content', {})
                if 'parts' in content and content['parts']:
                    ai_message = content['parts'][0].get('text', 'No text found in response.')
                else:
                    ai_message = 'Empty response from AI.'
            else:
                # Handle cases like safety blocks
                prompt_feedback = response_data.get('promptFeedback', {})
                block_reason = prompt_feedback.get('blockReason', 'Unknown reason')
                ai_message = f"Response blocked due to: {block_reason}"

            return jsonify({"reply": ai_message})

    except urllib.error.HTTPError as e:
        error_body = e.read().decode('utf-8')
        return jsonify({"error": f"Failed to get response from AI. HTTP Error: {e.code}. Details: {error_body}"}), 500
    except Exception as e:
        return jsonify({"error": f"An unexpected error occurred while contacting AI: {str(e)}"}), 500

if __name__ == '__main__':
    # Use 0.0.0.0 to make it accessible from the network
    app.run(host='0.0.0.0', port=8000, debug=False)