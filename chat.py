import ollama
message=[{"role":"system","content":"you are friendly assistent"}]
while True:
    user_prompt=input("you")
    user_role={"role"="user","content"=user_prompt}
    message.append(user_role)