from langchain_ollama import chatOllama
model_name="llama3.2:latest"
llm=chatOllama(model_name=model_name)
response=llm.invoke("what is AI")  
print(response.content)f    