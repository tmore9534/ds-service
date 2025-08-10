from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_openai import ChatOpenAI
from langchain_mistralai import ChatMistralAI
import os
from app.model.Expense import Expense

class LLMService:
    """Service to interact with the LLM API."""

    def __init__(self):
        load_dotenv()
        self.prompt = ChatPromptTemplate.from_messages( # prompt engineering.
            [
                (
                    "system",
                    "You are an expert extraction algorithm. "
                    "Only extract relevant information from the text. "
                    "If you do not know the value of an attribute asked to extract, "
                    "return null for the attribute's value.",
                ),
                ("human", "{text}")
        ]
        )
        self.apiKey = os.getenv("OPENAI_API_KEY")
        self.llm = ChatMistralAI(api_key=self.apiKey, model="mistral-large-latest")
        # Create a pipeline: take the formatted prompt from ChatPromptTemplate, 
        # send it to the Mistral LLM, and return the output as a validated Expense object.
        self.runnable = self.prompt | self.llm.with_structured_output(schema=Expense) 
    
    def runLLM(self, message):
        """Run the LLM with the provided message."""

        # this invokes the LLM pipeline with the provided message. ChatPromptTemplate is callbackable in langchain,
        # so it can be used as a callable to format the message.
        return self.runnable.invoke({"text": message})
        
