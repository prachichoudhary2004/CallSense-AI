# Customer Call Transcript Analyzer

A Flask web application that analyzes customer call transcripts using the Groq API to generate summaries and sentiment analysis, then saves results to CSV.

## Features

- **Web Interface**: Simple HTML form to paste transcripts and get instant analysis
- **REST API**: POST endpoint `/analyze` for programmatic access
- **Groq Integration**: Uses Groq API for AI-powered summary and sentiment analysis
- **CSV Storage**: Automatically saves all results to `call_analysis.csv`
- **Mock Mode**: Works without API key for testing and demos
- **Error Handling**: Robust error handling with clear error messages

## Installation

1. **Create a virtual environment:**
   ```bash
   python -m venv venv
   ```

2. **Activate the virtual environment:**
   - Windows: `venv\Scripts\activate`
   - macOS/Linux: `source venv/bin/activate`

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

### Set up Groq API Key

**Option 1: Environment Variable**
```bash
export GROQ_API_KEY=your_groq_api_key_here
```

**Option 2: .env file (recommended)**
Create a `.env` file in the project directory:
```
GROQ_API_KEY=your_groq_api_key_here
```

### Mock Mode
If no `GROQ_API_KEY` is provided, the app runs in mock mode with simulated responses for testing.

## Usage

### Start the Server
```bash
python app.py
```

The server will start at `http://127.0.0.1:5000`

### Web Interface
1. Open `http://127.0.0.1:5000` in your browser
2. Paste a customer call transcript in the textarea
3. Click "Analyze Transcript"
4. View the summary and sentiment results
5. Results are automatically saved to `call_analysis.csv`

### API Usage

**Analyze a transcript:**
```bash
curl -X POST http://127.0.0.1:5000/analyze \
  -H "Content-Type: application/json" \
  -d '{"transcript":"Hi, I was trying to book a slot yesterday but the payment failed and I keep getting an error. I tried again and it charged me twice. I am frustrated and want a refund."}'
```

**Expected Response:**
```json
{
  "transcript": "Hi, I was trying to book a slot yesterday but the payment failed and I keep getting an error. I tried again and it charged me twice. I am frustrated and want a refund.",
  "summary": "Customer experienced payment failures while booking and was double-charged, requesting a refund.",
  "sentiment": "negative"
}
```

## CSV Output

Results are saved to `call_analysis.csv` with the following format:
```csv
Transcript,Summary,Sentiment
"Hi, I was trying to book a slot yesterday but the payment failed and I keep getting an error. I tried again and it charged me twice. I am frustrated and want a refund.","Customer experienced payment failures while booking and was double-charged, requesting a refund.",negative
```

## API Endpoints

### GET /
- Returns the web interface HTML form

### POST /analyze
- **Input**: JSON with `transcript` field
- **Output**: JSON with `transcript`, `summary`, and `sentiment` fields
- **Errors**: Returns appropriate HTTP status codes with error messages

## Sample Test Commands

See `README_demo_commands.txt` for quick test commands.

## Files Structure

- `app.py` - Main Flask application
- `requirements.txt` - Python dependencies
- `sample_transcripts.txt` - Sample transcripts for testing
- `call_analysis.csv` - Generated CSV with analysis results
- `video_script.txt` - Demo video script
- `README_demo_commands.txt` - Quick test commands

## Troubleshooting

1. **Import errors**: Ensure virtual environment is activated and dependencies are installed
2. **API errors**: Check your Groq API key is valid and has sufficient credits
3. **CSV errors**: Ensure write permissions in the project directory
4. **Port conflicts**: Change the port in `app.py` if 5000 is already in use

## Development

The application includes comprehensive error handling, logging, and is ready for production deployment with minor configuration changes.
