
import os
from pathlib import Path

from groq import Groq
from dotenv import load_dotenv

from prompt import SYSTEM_PROMPT
from models import MaintenanceResult


def classify_complaint(complaint):
    load_dotenv(Path(__file__).parent / ".env")

    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError(
            "GROQ_API_KEY is missing. Check your .env file."
        )
    model_name = os.getenv(
        "GROQ_MODEL",
        "openai/gpt-oss-120b"
    )
    client = Groq(api_key=api_key)

    response = client.chat.completions.create(

        model=model_name,

        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": f"Analyze this complaint: {complaint}"
            }
        ],

        response_format={
            "type": "json_object"
        },

        temperature=0.1,
        max_completion_tokens=300
    )

    content = response.choices[0].message.content

    # Validate AI response
    validated_result = MaintenanceResult.model_validate_json(
        content
    )

    # Generate final structured result
    result = {
        "complaint": complaint,
        **validated_result.model_dump()
    }

    return result
