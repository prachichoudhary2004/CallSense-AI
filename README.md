📞 CallSense-AI

Analyze customer call transcripts with AI-powered summarization & sentiment detection.

🚀 Overview

CallSense-AI is a Python-based application that processes customer call transcripts to generate concise summaries and detect the customer’s sentiment. The results are saved into a structured CSV file, making it easier for businesses to analyze customer interactions at scale.

This project demonstrates how LLMs + sentiment analysis can streamline customer support and feedback insights.

✨ Features

📝 Input a customer call transcript (via API endpoint or command line).

🤖 Uses Groq API to:

Summarize conversations into 2–3 sentences.

Classify sentiment as Positive / Neutral / Negative.

📊 Saves results into call_analysis.csv with the following columns:

Transcript | Summary | Sentiment

🖥️ Prints results directly in the console for instant feedback.

⚙️ Tech Stack

Python 3.9+

FastAPI / Flask (for endpoints, if running as a service)

Groq API (for summarization & sentiment analysis)

Pandas (for CSV handling)

📂 Project Structure
CallSense-AI/
│
├── app.py                # Main application script
├── requirements.txt      # Dependencies
├── call_analysis.csv     # Output file (generated after running)
├── .env                  # API key configuration (not included in repo)
└── README.md             # Project documentation

▶️ Getting Started
1️⃣ Clone the repository
git clone https://github.com/prachichoudhary2004/CallSense-AI.git
cd CallSense-AI

2️⃣ Create a virtual environment (recommended)
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ Configure API Key

Create a .env file in the root directory and add your Groq API key:

GROQ_API_KEY=your_api_key_here

5️⃣ Run the app
python app.py

📊 Example

Input Transcript:

Hi, I was trying to book a slot yesterday but the payment failed. Can you help me reschedule?


Output (Console & CSV):

Transcript: Hi, I was trying to book a slot yesterday but the payment failed. Can you help me reschedule?
Summary: Customer faced a payment failure while booking a slot and is seeking help to reschedule.
Sentiment: Negative


Saved in call_analysis.csv:

Transcript	Summary	Sentiment
Hi, I was trying to book a slot yesterday but the payment failed. Can you help me reschedule?	Customer faced a payment failure while booking a slot and is seeking help to reschedule.	Negative
📌 Future Improvements

Support for batch transcript uploads.

Advanced emotion detection (e.g., frustration, happiness).

Export results into JSON / Excel / Database.

🤝 Contributing

Contributions are welcome! Feel free to fork the repo and submit pull requests with improvements or new features.


Built with ❤️ by Prachi Choudhary:

🔗 GitHub: prachichoudhary2004
💼 LinkedIn: Prachi Choudhary
✉️ Reach me at: prachichoudhary.0504@gmail.com
