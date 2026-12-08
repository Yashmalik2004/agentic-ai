from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()

result = client.responses.create(
    model="gpt-4o",
    input="What is a neural network?"
)

print(result)
