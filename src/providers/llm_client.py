"""LLM Client: Wrapper centralizado para chamadas Groq."""

from typing import List, Dict
import time
from src.utils.logger import Logger


class LLMClient:
    """Wrapper robusto para chamadas Groq chat completion."""

    def __init__(self, groq_client, model: str = "mixtral-8x7b-32768", temperature: float = 0.3, verbose: bool = False):
        """
        Initialize LLM Client.

        Args:
            groq_client: Instância do Groq client
            model: Model ID a usar
            temperature: Temperatura de geração
            verbose: Se True, mostra logs detalhados
        """
        self.client = groq_client
        self.model = model
        self.temperature = temperature
        self.verbose = verbose
        self.logger = Logger("LLMClient")
        self.call_count = 0
        self.total_tokens = 0

    def call(self, messages: List[Dict[str, str]], max_tokens: int = 500) -> str:
        """
        Make a chat completion call.

        Args:
            messages: Lista de mensagens [{"role": "user", "content": "..."}]
            max_tokens: Máximo de tokens na resposta

        Returns:
            String com o conteúdo da resposta
        """
        try:
            if self.verbose:
                self.logger.info(f"Calling {self.model} with {len(messages)} message(s)")

            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                max_tokens=max_tokens,
                temperature=self.temperature
            )

            self.call_count += 1
            if hasattr(response, 'usage'):
                self.total_tokens += response.usage.total_tokens

            content = response.choices[0].message.content
            if self.verbose:
                self.logger.success(f"Response received ({len(content)} chars)")
            return content

        except Exception as e:
            self.logger.error(f"Failed to call LLM: {str(e)}")
            raise

    def get_stats(self) -> Dict[str, int]:
        """Get call statistics."""
        return {
            "total_calls": self.call_count,
            "total_tokens": self.total_tokens,
            "avg_tokens_per_call": self.total_tokens // self.call_count if self.call_count > 0 else 0
        }

    def reset_stats(self):
        """Reset call statistics."""
        self.call_count = 0
        self.total_tokens = 0
