from pathlib import Path


class PromptLoader:
    """
    Loads prompt templates from the prompts directory and
    formats them using keyword arguments.
    """

    def __init__(self, prompts_dir: Path | None = None):
        if prompts_dir is None:
            self.prompts_dir = (
                Path(__file__).resolve().parent.parent / "prompts"
            )
        else:
            self.prompts_dir = Path(prompts_dir)

    def load(self, filename: str, **kwargs) -> str:
        """
        Load and format a prompt template.

        Example:
            load(
                "planner_prompt.txt",
                query="Find me a laptop"
            )
        """

        prompt_path = self.prompts_dir / filename

        if not prompt_path.exists():
            raise FileNotFoundError(
                f"Prompt file '{filename}' not found in '{self.prompts_dir}'."
            )

        prompt = prompt_path.read_text(encoding="utf-8")

        if kwargs:
            try:
                prompt = prompt.format(**kwargs)
            except KeyError as e:
                raise ValueError(
                    f"Missing prompt variable: {e.args[0]}"
                ) from e

        return prompt