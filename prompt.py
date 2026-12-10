import ollama
#Role
system_role_content="youu are an beauty product reviewer and you will write a review for the product"
#Task
user_role_content_v1="write a review for the product "
#Constrant
user_role_content_v2="""
it should 50 words,review:suggest to the people who are not using it and give the good review
"""
#format
user_role_content_v3 ="""
it should 50 words,review:suggest to the people who are not using it and give the good review
format:it should contain tne bullets and it should contain the point after the point 
"""
#Example
user_role_content_v4="""
it should 50 words,review:suggest to the people who are not using it and give the good review
Example:it should contain the skin type and for the skin tone
"""
#Zero shot prompt
user_role_content_v5="write a review for the product "
#think first prompt
user_role_content_v6="""think about the product and then write a review for the product """

messages= [
    {
         "role":"system","content":system_role_content
    },

    {
         "role":"user","content":user_role_content_v6
    }
]
model_name="llama3.2:latest"
response=ollama.chat(model=model_name,messages=messages)
print(response.message.content)
