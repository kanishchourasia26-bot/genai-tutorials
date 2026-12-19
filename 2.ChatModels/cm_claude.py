from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv
import os

load_dotenv()

# Get workspace ID from environment if available
workspace_id = os.getenv("ANTHROPIC_WORKSPACE_ID")

# Configure the model with workspace ID if provided
if workspace_id:
    model = ChatAnthropic(
        model="claude-3-5-sonnet-20241022",
        default_headers={"anthropic-workspace-id": workspace_id}
    )
else:
    # Try without workspace ID (may work with some API keys)
    model = ChatAnthropic(model="claude-3-5-sonnet-20241022")

result = model.invoke("what is your name")
print(result.content)