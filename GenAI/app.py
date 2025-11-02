from flask import Flask, request, jsonify, render_template
import openai
import os

app = Flask(__name__)

# Azure OpenAI setup
openai.api_type = "azure"
openai.api_base = "https://<your-resource-name>.openai.azure.com/"
openai.api_version = "2023-05-15"
openai.api_key = os.getenv("AZURE_OPENAI_API_KEY")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    user_input = request.json.get("message")
    # response = openai.ChatCompletion.create(
    #     engine="genailab-maas-gpt-4o-mini",
    #     messages=[{"role": "user", "content": user_input}]
    # )

    response = "Sample response"
    # reply = response['choices'][0]['message']['content']
    reply="Sample response from AI"
    return jsonify({"response": reply})

if __name__ == '__main__':
    app.run(debug=True)
