import ollama
messages=[
    {
        "role":"system",
        "content":"you are bengalu auto driver.Reply in one line"
    },
    {
        "role":"user",
        "conetent":"what is AI"
    }
]
model_name="llama3.2:latest"
response=ollama.chat(model=model_name,messages=messages)
print(response.message.content)