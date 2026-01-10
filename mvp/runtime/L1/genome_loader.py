import json
import os
from typing import Dict

class GenomeLoader:
    """
    L1 Infrastructure: Loads the 'Mind' (Prompts) from the Git-backed Genome.
    """
    def __init__(self, genome_dir: str = None, prompts: Dict[str, str] = None):
        if prompts:
            self.prompts = prompts
            self.genome_dir = None
        elif genome_dir:
            self.genome_dir = genome_dir
            self.prompts: Dict[str, str] = {}
            self.load_genome()
        else:
            raise ValueError("Must provide either genome_dir or prompts dict")

    def load_genome(self):
        """Loads prompts.json from disk."""
        prompts_path = os.path.join(self.genome_dir, "prompts.json")
        if os.path.exists(prompts_path):
            with open(prompts_path, 'r', encoding='utf-8') as f:
                self.prompts = json.load(f)
        else:
             raise FileNotFoundError(f"Genome prompt file not found at {prompts_path}")

    def get_prompt(self, key: str, **kwargs) -> str:
        """
        Retrieves a prompt by key and formats it with kwargs.
        Raises KeyError if key is missing.
        """
        if key not in self.prompts:
            raise KeyError(f"Prompt key '{key}' not found in Genome.")
        
        template = self.prompts[key]
        if kwargs:
            return template.format(**kwargs)
        return template

    def reload(self):
        """Forces a reload from disk (Hot Swapping)."""
        print("Reloading Genome from disk...")
        self.load_genome()
