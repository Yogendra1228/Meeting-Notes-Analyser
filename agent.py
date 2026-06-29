import json
import os

from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

load_dotenv()

project_client = AIProjectClient(
    endpoint=os.getenv("PROJECT_ENDPOINT"),
    credential=DefaultAzureCredential(),
    allow_preview=True,
)

openai_client = project_client.get_openai_client()


def analyze_meeting(notes: str):

    agent = project_client.agents.get(
        agent_name=os.getenv("AGENT_NAME")
    )

    conversation = openai_client.conversations.create(
        items=[
            {
                "type": "message",
                "role": "user",
                "content": notes
            }
        ]
    )

    response = openai_client.responses.create(
        conversation=conversation.id,
        extra_body={
            "agent_reference": {
                "type": "agent_reference",
                "name": agent.name
            }
        }
    )

    openai_client.conversations.delete(
        conversation_id=conversation.id
    )

    result = json.loads(response.output_text)

    if "output" in result:
        return json.loads(result["output"])

    return result