from flask import Flask, jsonify
import requests

app = Flask(__name__)


@app.route('/crypto', methods=['GET'])
def get_bitcoin_price():
    try:
      
        result = {
            "USD": "42,000.50",
            "EUR": "39,500.30", 
            "GBP": "34,800.70"
        }
        
        return jsonify(result)
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500




if __name__ == '__main__':
    print("═" * 50)
    print("📋 Доступні маршрути:")
    print("   • http://localhost:5000/crypto")
    print("═" * 50)
    
    app.run(debug=True, port=5000, host='0.0.0.0')