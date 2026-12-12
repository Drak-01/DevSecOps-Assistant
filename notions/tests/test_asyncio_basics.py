import asyncio
from litellm import acompletion
from dotenv import load_dotenv

load_dotenv()

async def main():
    answer = await acompletion(
        model="ollama/qwen2.5-coder:latest",
        api_base="http://localhost:11434",
        messages=[{
            "role":"user",
            "content": "Qu'est ce qu'un multi-stage build Docker ?"
        }]
    )

    print(answer.choices[0].message.content)

asyncio.run(main())
