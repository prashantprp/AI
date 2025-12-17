from anthropic import AnthropicVertex
import os


PROJECT_ID = os.getenv("ANTHROPIC_VERTEX_PROJECT_ID")
REGION = os.getenv("CLOUD_ML_REGION")   # or e.g. "us-central1" depending on your org setup

#  Available Models

#   - claude-opus-4-5-20251101 - Most capable (Opus 4.5)
#   - claude-sonnet-4-5-20250929 - Balanced performance (Sonnet 4.5)
#   - claude-haiku-4-5-20250610 - Fast and efficient (Haiku 4.5)

client = AnthropicVertex(project_id=PROJECT_ID, region=REGION)

resp = client.messages.create(
    model="claude-sonnet-4-5@20250929",  # pick a Claude model available in Vertex AI
    max_tokens=300,
    messages=[{"role": "user", "content": "Give me a 5-bullet summary of why ADC is keyless."}]
)

print(resp.content[0].text)