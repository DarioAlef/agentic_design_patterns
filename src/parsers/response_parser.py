"""Response Parser: Extração e parsing robusto de respostas LLM."""

import json
import re
from typing import Dict, Any
from src.utils.logger import Logger


class ResponseParser:
    """Parseia respostas LLM com tratamento de erro robusto."""

    logger = Logger("ResponseParser")

    @staticmethod
    def extract_json(text: str, fallback: Dict = None) -> Dict[str, Any]:
        """
        Extract JSON from text robustly.

        Args:
            text: Texto contendo JSON
            fallback: Dict padrão se extraction falhar

        Returns:
            Dictionary com dados extraídos
        """
        if fallback is None:
            fallback = {}

        try:
            # Tentativa 1: Assumir que é JSON puro
            return json.loads(text)
        except json.JSONDecodeError as e:
            pass

        try:
            # Tentativa 2: Procurar por objeto JSON entre chaves (greedy - pega tudo)
            match = re.search(r'\{[\s\S]*\}', text)
            if match:
                json_str = match.group()
                return json.loads(json_str)
        except (json.JSONDecodeError, AttributeError):
            pass

        try:
            # Tentativa 3: Procurar por objeto JSON mais conservador
            matches = re.findall(r'\{[^{}]*\}', text)
            if matches:
                for json_str in matches:
                    try:
                        return json.loads(json_str)
                    except json.JSONDecodeError:
                        continue
        except Exception:
            pass

        # Fallback: retornar default
        ResponseParser.logger.warning("Couldn't parse JSON, using fallback")
        return fallback

    @staticmethod
    def parse_judge_scores(text: str) -> Dict[str, float]:
        """
        Parse judge evaluation scores from LLM response.

        Args:
            text: Resposta do LLM judge

        Returns:
            Dict com scores (completeness, accuracy, clarity, actionability, overall)
        """
        # Default scores
        default_scores = {
            "completeness": 0.5,
            "accuracy": 0.5,
            "clarity": 0.5,
            "actionability": 0.5,
            "overall_score": 0.5,
            "feedback": ""
        }

        # Try to parse JSON first
        data = ResponseParser.extract_json(text, {})

        if not data:
            return default_scores

        # Normalize keys to lowercase
        data_lower = {k.lower(): v for k, v in data.items()}

        # Extract scores and normalize to 0-1 range
        scores = {
            "completeness": float(data_lower.get("completeness", 5)) / 10,
            "accuracy": float(data_lower.get("accuracy", 5)) / 10,
            "clarity": float(data_lower.get("clarity", 5)) / 10,
            "actionability": float(data_lower.get("actionability", 5)) / 10,
            "feedback": str(data_lower.get("feedback", ""))
        }

        # Calculate overall score
        values = [v for k, v in scores.items() if k != "feedback"]
        scores["overall_score"] = sum(values) / len(values) if values else 0.5

        return scores

    @staticmethod
    def extract_text_between(text: str, start: str, end: str) -> str:
        """Extract text between two markers."""
        try:
            start_idx = text.find(start)
            end_idx = text.find(end, start_idx + len(start))
            if start_idx >= 0 and end_idx > start_idx:
                return text[start_idx + len(start):end_idx].strip()
        except Exception:
            pass
        return ""
