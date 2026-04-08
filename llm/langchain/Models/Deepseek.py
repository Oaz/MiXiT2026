import getpass
import os

from langchain_deepseek import ChatDeepSeek
from langchain_core.language_models import BaseChatModel
from Models.Model import Model


class DeepSeek(Model):
  def __init__(self, model: str):
    super().__init__(model)

  def create(self, temperature) -> BaseChatModel:
    if not os.environ.get("DEEPSEEK_API_KEY"):
      os.environ["DEEPSEEK_API_KEY"] = getpass.getpass("Enter your DeepSeek AI API key: ")
    return ChatDeepSeek(
      model=self.name,
      temperature=temperature,
    )
