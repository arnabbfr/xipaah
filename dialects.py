from abc import ABC, abstractmethod


class BaseDialect(ABC):
    """
    Abstract Base Class — defines the blueprint every dialect must follow.
    No if-else blocks needed; each dialect handles its own logic.
    """

    @abstractmethod
    def get_dialect_name(self) -> str:
        """Returns the name of the dialect."""
        pass

    @abstractmethod
    def get_vocabulary_hints(self) -> str:
        """Returns key vocabulary/grammar hints injected into the AI prompt."""
        pass

    def format_prompt(self, text: str, direction: str) -> str:
        """
        Builds the full prompt for the LLM.
        direction: 'to_dialect' or 'to_english'
        """
        vocab = self.get_vocabulary_hints()
        dialect_name = self.get_dialect_name()

        if direction == "to_dialect":
            return (
                f"You are an expert linguist specializing in the {dialect_name} language of Assam, India.\n"
                f"Use these vocabulary and grammar notes to guide your translation:\n{vocab}\n\n"
                f"Translate the following English or Assamese text into {dialect_name}.\n"
                f"Provide only the translation, no explanation.\n\n"
                f"Text: {text}\n"
                f"Translation:"
            )
        else:  # to_english
            return (
                f"You are an expert linguist specializing in the {dialect_name} language of Assam, India.\n"
                f"Use these vocabulary and grammar notes to guide your translation:\n{vocab}\n\n"
                f"Translate the following {dialect_name} text into English.\n"
                f"Provide only the translation, no explanation.\n\n"
                f"Text: {text}\n"
                f"Translation:"
            )


class TiwaDialect(BaseDialect):
    """Concrete class for the Tiwa (Lalung) dialect of Assam."""

    def get_dialect_name(self) -> str:
        return "Tiwa"

    def get_vocabulary_hints(self) -> str:
        return (
            "- Tiwa is a Tibeto-Burman language spoken in central Assam and Meghalaya.\n"
            "- Common words: 'nang' (you), 'ang' (I/me), 'dao' (go), 'pha' (come), 'mising' (person).\n"
            "- Greetings: 'Khurai' (hello/welcome).\n"
            "- Sentence structure is Subject-Object-Verb (SOV), unlike English.\n"
            "- Use phonetically approximate translations when exact words are unavailable."
        )


class AhomDialect(BaseDialect):
    """Concrete class for the Tai Ahom dialect — a historical language of Assam."""

    def get_dialect_name(self) -> str:
        return "Tai Ahom"

    def get_vocabulary_hints(self) -> str:
        return (
            "- Tai Ahom is a Tai-Kadai language, historically used by the Ahom kingdom (1228-1826).\n"
            "- Common words: 'khun' (person/human), 'mung' (land/country), 'chao' (lord/master), 'nam' (water).\n"
            "- It is a tonal language; approximate tones in romanized form.\n"
            "- Numbers: 'nueng'(1), 'song'(2), 'sam'(3), 'si'(4), 'ha'(5).\n"
            "- Use scholarly reconstructions where direct translation is uncertain."
        )


class KarbiDialect(BaseDialect):
    """Concrete class for the Karbi dialect of the Karbi Anglong hills."""

    def get_dialect_name(self) -> str:
        return "Karbi"

    def get_vocabulary_hints(self) -> str:
        return (
            "- Karbi (Mikir) is a Tibeto-Burman language spoken in Karbi Anglong, Assam.\n"
            "- Common words: 'ingo' (I), 'ningo' (you), 'peng' (house), 'arnam' (water), 'amei' (mother).\n"
            "- Greetings: 'Boom boom' (thank you), 'Kelong' (hello).\n"
            "- SOV sentence structure, with verb at the end.\n"
            "- Use phonetically approximate translations when exact words are unavailable."
        )


class DimasaDialect(BaseDialect):
    """Concrete class for the Dimasa dialect of the Dima Hasao district."""

    def get_dialect_name(self) -> str:
        return "Dimasa"

    def get_vocabulary_hints(self) -> str:
        return (
            "- Dimasa is a Tibeto-Burman language spoken in Dima Hasao and Cachar, Assam.\n"
            "- Common words: 'nai' (water), 'dao' (go), 'brai' (big), 'sangba' (friend), 'ama' (mother).\n"
            "- Greetings: 'Yaosang' (hello).\n"
            "- SOV sentence structure.\n"
            "- Closely related to Bodo; borrow Bodo approximations when Dimasa terms are unavailable."
        )


# ──────────────────────────────────────────────
# FACTORY METHOD PATTERN
# ──────────────────────────────────────────────

class DialectFactory:
    """
    Factory class — decouples the caller from knowing which dialect class to instantiate.
    Adding a new dialect = adding one line here. No other code changes needed.
    """

    _registry = {
        "tiwa":   TiwaDialect,
        "ahom":   AhomDialect,
        "karbi":  KarbiDialect,
        "dimasa": DimasaDialect,
    }

    @staticmethod
    def create(dialect_name: str) -> BaseDialect:
        """
        Returns the correct dialect object based on user selection.
        Raises ValueError if the dialect is not registered.
        """
        key = dialect_name.lower().strip()
        if key not in DialectFactory._registry:
            available = ", ".join(DialectFactory._registry.keys())
            raise ValueError(f"Dialect '{dialect_name}' not found. Available: {available}")
        return DialectFactory._registry[key]()

    @staticmethod
    def available_dialects() -> list:
        return list(DialectFactory._registry.keys())
