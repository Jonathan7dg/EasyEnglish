import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

# El nombre dentro de os.getenv debe ser IGUAL al del .env
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def generar_contenido_leccion(tema: str, nivel: str):
    # Usamos el 1.5-flash que es más estable para evitar el error 429
    response = client.models.generate_content(
        model="gemini-3-flash-preview", 
        contents=f"eres un profesor de inglés experto. crea una lección para nivel {nivel} sobre el tema '{tema}'. incluye explicación, vocabulario y ejemplos."
    )
    return response.text


