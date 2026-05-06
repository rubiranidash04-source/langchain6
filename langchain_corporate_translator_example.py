from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load environment variables
load_dotenv()

# Initialize model
model = ChatOpenAI(
    model="gpt-3.5-turbo",
    temperature=0.5,
    max_tokens=150
)

# Create prompt template
prompt = PromptTemplate.from_template(
    """
    Convert the following informal or rude message into professional corporate language
    without changing its original meaning.

    Message:
    {message}
    """
)

# Create output parser
parser = StrOutputParser()

# Create LCEL chain
chain = prompt | model | parser

# Reusable function
def corporate_translator(user_input):
    response = chain.invoke({"message": user_input})
    return response

# Example input
text = "Why didn't you finish this work yet?"

# Run translator
result = corporate_translator(text)

# Print result
print("Original Message:\n")
print(text)

print("\nProfessional Corporate Response:\n")