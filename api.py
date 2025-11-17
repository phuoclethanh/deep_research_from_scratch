# import openai

# client = openai.OpenAI(
#     base_url="https://aiportalapi.stu-platform.live/use/",
#     api_key="sk-1XVTgvInZ1td798TVggl6A"
# )

# response = client.chat.completions.create(
#     model="GPT-5",
#     messages=[{"role": "user", "content": "Hello!"}]
# )

# print(response.choices[0].message.content)
from langsmith import Client
client = Client()  # Sẽ dùng env key
try:
    projects = client.list_projects()
    print("API OK! Projects:", [p.name for p in projects[:3]])  # Liệt kê 3 project đầu
except Exception as e:
    print("API Error:", str(e))