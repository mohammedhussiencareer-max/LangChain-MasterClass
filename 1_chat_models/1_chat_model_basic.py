from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()
model=ChatOpenAI(model_name="gpt-4o", temperature=0.7)

result=model.invoke("Tell me a joke about programming.")

print(result)
print(result.content)