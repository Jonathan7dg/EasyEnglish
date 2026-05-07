import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def generar_leccion_ingles(nivel, tema):
    model = genai.GenerativeModel('gemini-1.5-flash')
    prompt = f"Genera una lección de inglés corta para nivel {nivel} sobre el tema: {tema}. Incluye vocabulario y una frase de ejemplo."
    
    response = model.generate_content(prompt)
    return response.text

