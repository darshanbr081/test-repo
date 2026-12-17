import openai
from langchain.chat_models import ChatOpenAI
from pydantic import validator

# Deprecated: global api_key assignment
openai.api_key = "sk-test-key"

# Deprecated: openai.ChatCompletion.create
response = openai.ChatCompletion.create(
    model="gpt-4",
    messages=[{"role": "user", "content": "Hello"}]
)
print(response)

# Deprecated: LangChain old import
llm = ChatOpenAI(model="gpt-4")

# Deprecated: Pydantic v1 validator
class MyModel:
    name: str

    @validator("name")
    def check_name(cls, v):
        return v
