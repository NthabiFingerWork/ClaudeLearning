from anthropic import Anthropic
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

client = Anthropic(
    api_key=os.getenv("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")
)

response = client.messages.create(
    model="claude-sonnet-4-5",
    max_tokens=200,
    messages=[
        {"role": "user", "content": "Explain AI like I'm 10 years old"}
    ]
)

print(response.content[0].text)