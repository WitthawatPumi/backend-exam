## Question
![](/assets/q_idempotency.png)
## Response Section

Idempotency คือ การเรียก API เดิมช้ำกี่ครั้งจะต้องได้ผลสุดท้ายของระบบเหมือนเดิมกับการเรียกเพียงครั้งเดียว เช่น DELETE แบบ idempotency ครั้งแรก user id 1 โดนลบแล้ว ยิงช้ำที่ user id 1 อีก 10 ครั้ง ต่อเป็น user not found

<!-- 
from flask import Flask, request, jsonify

app = Flask(__name__)

transactions = []
processed_keys = {}

@app.route("/transfer", methods=["POST"])
def transfer():

    idempotency_key = request.headers.get("Idempotency-Key")

    if not idempotency_key:
        return jsonify({
            "error": "Idempotency-Key required"
        }), 400

    if idempotency_key in processed_keys:
        return jsonify(processed_keys[idempotency_key])

    data = request.json

    transaction = {
        "transaction_id": len(transactions) + 1,
        "amount": data["amount"]
    }

    transactions.append(transaction)

    response = {
        "message": "Transfer successful",
        "transaction": transaction
    }

    processed_keys[idempotency_key] = response

    return jsonify(response)

if __name__ == "__main__":
    app.run(debug=True) -->