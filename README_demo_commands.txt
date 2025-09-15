# Quick Demo Commands for Customer Call Transcript Analyzer

## Start the Application
```bash
python app.py
```

## Test via Web Interface
Open browser: http://127.0.0.1:5000

## Test via curl (API)

### Basic test with sample transcript:
```bash
curl -X POST http://127.0.0.1:5000/analyze -H "Content-Type: application/json" -d "{\"transcript\":\"Hi, I was trying to book a slot yesterday but the payment failed and I keep getting an error. I tried again and it charged me twice. I am frustrated and want a refund.\"}"
```

### Test with positive sentiment:
```bash
curl -X POST http://127.0.0.1:5000/analyze -H "Content-Type: application/json" -d "{\"transcript\":\"Hello! I just wanted to call and say thank you so much for the excellent service yesterday. The technician was very professional and fixed my issue quickly. I am really happy with the support.\"}"
```

### Test with neutral sentiment:
```bash
curl -X POST http://127.0.0.1:5000/analyze -H "Content-Type: application/json" -d "{\"transcript\":\"Hi, I am calling to inquire about my account status. I need to update my billing address and also want to know when my next service appointment is scheduled.\"}"
```

## Python requests example:
```python
import requests
import json

url = "http://127.0.0.1:5000/analyze"
data = {
    "transcript": "Hi, I was trying to book a slot yesterday but the payment failed and I keep getting an error. I tried again and it charged me twice. I am frustrated and want a refund."
}

response = requests.post(url, json=data)
print(json.dumps(response.json(), indent=2))
```

## Check CSV output:
```bash
cat call_analysis.csv
```

## One-liner to test and view results:
```bash
curl -X POST http://127.0.0.1:5000/analyze -H "Content-Type: application/json" -d "{\"transcript\":\"Test transcript for quick demo\"}" && echo "" && cat call_analysis.csv
```
