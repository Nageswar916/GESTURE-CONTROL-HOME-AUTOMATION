from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.json
    if data and data.get('event') == 'payment.captured':
        print("Payment Received!")
        with open("payment_status.txt", "w") as file:
            file.write("PAID")
    return jsonify({"status": "success"}), 200

if __name__ == '__main__':
    app.run(port=5000)
