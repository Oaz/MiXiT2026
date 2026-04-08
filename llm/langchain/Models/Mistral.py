import getpass
import os
from langchain_core.language_models import BaseChatModel
from langchain_mistralai import ChatMistralAI
from Models.Model import Model


class Mistral(Model):
  def __init__(self, model: str):
    super().__init__(model)

  def create(self, temperature) -> BaseChatModel:
    if not os.environ.get("MISTRAL_API_KEY"):
      os.environ["MISTRAL_API_KEY"] = getpass.getpass("Enter your Mistral API key: ")
    return ChatMistralAI(
      model_name=self.name,
      temperature=temperature,
      max_tokens=None,
    )
