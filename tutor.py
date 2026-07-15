import os
from dotenv import load_dotenv
from google import genai
load_dotenv()
client=genai.Client(api_key=os.environ["GEMINI_API_KEY"])
def get_answer(question,language,difficulty):
    prompt=f'''You are a programming tutor.
Language:{language}
Difficulty:{difficulty}
Question:{question}
Explain simply and include an example if appropriate.'''
    return client.models.generate_content(model="gemini-2.5-flash",contents=prompt).text
