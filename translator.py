from model_loader import ModelLoader
from dialects import BaseDialect, DialectFactory


class Translator:
    """
    Bridge class — sits between the UI and the AI engine.
    The UI calls translate(); it doesn't know or care about ModelLoader or prompts.
    """

    def __init__(self, model_path: str):
        
        self._model = ModelLoader.get_instance(model_path)

    def translate(self, text: str, dialect_name: str, direction: str = "to_dialect") -> dict:
        """
        Main translation method.

        Args:
            text:         The input text to translate.
            dialect_name: e.g. 'tiwa', 'ahom', 'karbi', 'dimasa'
            direction:    'to_dialect' (English/Assamese → dialect)
                          'to_english' (dialect → English)

        Returns:
            dict with keys: 'dialect', 'direction', 'input', 'output'
        """
        # Factory creates the right dialect object
        dialect: BaseDialect = DialectFactory.create(dialect_name)

        # Dialect builds its own prompt
        prompt = dialect.format_prompt(text, direction)

        # Model generates the response
        result = self._model.generate(prompt, max_tokens=200)

        return {
            "dialect":   dialect.get_dialect_name(),
            "direction": direction,
            "input":     text,
            "output":    result
        }

    def available_dialects(self) -> list:
        return DialectFactory.available_dialects()
