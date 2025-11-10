# ai_services/feedback.py
import openai

openai.api_key = 'your_openai_key'

def generate_feedback(synopsis):
    prompt = f"Give feedback and a summary for this project synopsis:\n\n{synopsis}"
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    )
    return response['choices'][0]['message']['content']
