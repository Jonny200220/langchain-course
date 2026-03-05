from dotenv import load_dotenv
load_dotenv()

from langchain_google_genai import ChatGoogleGenerativeAI

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.7,
)

pregunta = input("¿Qué quieres preguntar? ")
respuesta = llm.invoke(pregunta)

print(respuesta.content)