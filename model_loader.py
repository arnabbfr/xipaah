from llama_cpp import Llama

class ModelLoader:
    """
    Singleton class that controls instantiation of the LLM.
    Only one instance of the 1.88GB model will ever exist in RAM.
    """
    _instance = None  # Private class-level variable — the single instance

    def __init__(self, model_path: str):
        """Private-style constructor. Do not call directly — use get_instance()."""
        print("[ModelLoader] Loading model into RAM... please wait.")
        self._llm = Llama(
            model_path=model_path,
            n_ctx=2048,       # Context window size
            n_threads=8,      # Use 8 of your 10 CPU cores
            verbose=False     # Suppress noisy llama.cpp logs
        )
        print("[ModelLoader] Model loaded successfully.")

    @classmethod
    def get_instance(cls, model_path: str = None):
        """
        Static access method — the only way to get the model.
        Creates the instance on first call, returns the same one every time after.
        """
        if cls._instance is None:
            if model_path is None:
                raise ValueError("model_path must be provided on first call.")
            cls._instance = ModelLoader(model_path)
        return cls._instance

    def generate(self, prompt: str, max_tokens: int = 256) -> str:
        """Sends a prompt to the model and returns the response text."""
        output = self._llm(
            prompt,
            max_tokens=max_tokens,
            stop=["</s>", "\n\n"],
            echo=False
        )
        return output["choices"][0]["text"].strip()
