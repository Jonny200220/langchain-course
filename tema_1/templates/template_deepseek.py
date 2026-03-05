from dotenv import load_dotenv
load_dotenv()

from langchain_deepseek import ChatDeepSeek
from langchain.prompts import PromptTemplate

chat = ChatDeepSeek(model="deepseek-chat", temperature=0.7)

plantilla = PromptTemplate(
    input_variables=["nombre"],
    template="Saluda al usuario con su nombre.\nNombre del usuario: {nombre}\nAsistente:"
)

chain = plantilla | chat


resultado = chain.invoke({"nombre": "Jonny"})
print(resultado.content)