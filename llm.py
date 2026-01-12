from openai import OpenAI
import os
from dotenv import load_dotenv
    
def quest_gpt(textin):
    """
    Esta función interactúa con la API de OpenAI para generar respuestas utilizando el modelo gpt-3.5-turbo.
    
    Entrada:
    - textin: String con el contenido del mensaje que se enviará al modelo.

    Salida:
    - varout: String con la respuesta generada por el modelo.
    """

    load_dotenv()
    API_KEY = os.getenv("API_KEY")


    client = OpenAI(api_key=API_KEY) 
    response = client.chat.completions.create(
    #model="gpt-3.5-turbo",
    model="gpt-4o-mini",
    messages=[
    #{"role": "system", "content": "Toma conocimiento que David Araya es un ingeniero que trabaja en el ITISB"},
    {"role": "user", "content": textin}
    ]
    )
    choice = response.choices[0]
    varout=choice.message.content
    return varout
# Extrae contenido total