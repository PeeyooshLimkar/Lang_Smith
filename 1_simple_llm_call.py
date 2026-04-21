# LLM OOPs
# Observability, Monitoring, Alert, Evaluation, Prompt Experimentation
# Dataset Creation, User Feedback Integration, Collaboration

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

# Simple one-line prompt
prompt = PromptTemplate.from_template("{question}")

model = ChatOpenAI()
parser = StrOutputParser()

# Chain: prompt → model → parser
chain = prompt | model | parser

# Run it
result = chain.invoke({"question": "What is the capital of Peru?"})
print(result)




# What LangSmith Observe

# 1. Input and Output
# 2. All the intermediet steps
# 3. Latency
# 4. Token Usage
# 5. Cost
# 6. Error
# 7. Tags
# 8. Metadata
# 9. Feedback


# Core Concepts of LangSmith

# 1. Project
# 2. Trace :- Every execution of the project is call Trace
# 3. Run