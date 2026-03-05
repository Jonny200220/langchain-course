from dotenv import load_dotenv
load_dotenv()

from langchain_deepseek import ChatDeepSeek

llm = ChatDeepSeek(
model="deepseek-chat",  
temperature=0.5,  
streaming=False
)

pregunta = input("¿Qué quieres preguntar? \n")
respuesta = llm.invoke(pregunta)

print(respuesta.content)
