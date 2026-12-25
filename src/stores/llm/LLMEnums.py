from enum import Enum

class LLMEnums(Enum):
    OPENAI = "OPENAI"
    COHERE = "COHERE"

class OpenAIEnum(Enum):
   SYSTEM = "system"
   USER = "user"
   ASSISTANT = "assistant"   

class CohereEnum(Enum):
    SYSTEM = "system"
    USER = "user"
    ASSISTANT = "assistant" 
    
    DOCUMENT = "search_document"
    QUERY = "search_query"

class DocumenttypeEnum(Enum):
    DOCUMENT = "document"
    QUERY = "query"