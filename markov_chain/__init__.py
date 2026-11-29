"""Character-level Markov chain for generating names."""

from .model import MarkovChain
from .preprocessor import preprocess

__all__ = ["MarkovChain", "preprocess"]
