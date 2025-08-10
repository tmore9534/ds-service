from app.utils.MessageUtils import MessageUtils
from app.service.LLMService import LLMService

class MessageService:
    def __init__(self):
        self.messageUtil = MessageUtils()
        self.llmservice = LLMService()
    
    def processMessage(self, message: str):
        """Process the message to determine if it is a bank SMS and extract relevant information."""
        
        if self.messageUtil.isBankSms(message):
            # If the message is a bank SMS, run it through the LLM service to extract structured data.
            result = self.llmservice.runLLM(message)
            return result.model_dump() 
        else:
            return None
