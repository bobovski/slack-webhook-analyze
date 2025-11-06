from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/slack', methods=['POST'])
def slack_webhook():
    # Extract the 'text' parameter from Slack payload
    text = request.form.get('text', '')
    # Return a simple response confirming receipt
    return jsonify({
        'response_type': 'in_channel',
        'text': f'Received from Slack: "{text}"'
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000)
