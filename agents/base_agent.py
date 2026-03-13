from abc import ABC, abstractmethod
from langchain_google_genai import ChatGoogleGenerativeAI
from config import Config
import logging

class BaseAgent(ABC):

    """
    Base class for all LLM agents.

    Responsibilities:
    - provide shared LLM instance
    - enforce agent interface via abstract run()
    """

    def __init__(self):
        self.logger = logging.getLogger(self.__class__.__name__)
        self.llm = ChatGoogleGenerativeAI(
            model=Config.GEMINI_MODEL,
            google_api_key=Config.GEMINI_API_KEY,
            temperature=0.2
        )

    @abstractmethod
    def run(self, data):
        """
        Every agent must implement this method.

        Parameters
        ----------
        data : Any
            Input data required by the agent

        Returns
        -------
        Any
            Agent output
        """
        pass