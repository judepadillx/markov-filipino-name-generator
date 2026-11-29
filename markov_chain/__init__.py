"""Character-level Markov chain for generating names."""

from .model import MarkovChain
from .names_preprocessing import preprocess

__all__ = ["MarkovChain", "preprocess"]
