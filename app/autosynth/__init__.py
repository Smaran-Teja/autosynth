"""autosynth: LLM-assisted program synthesis from stubs, doctests, unittests and property tests."""

__version__ = "0.1.0"

# Load a .env file (e.g. with ANTHROPIC_API_KEY) from the working directory or its parents, if there is one.
from dotenv import find_dotenv as _find_dotenv, load_dotenv as _load_dotenv
_load_dotenv(_find_dotenv(usecwd=True))

#imports that we want to provide directly
from .src.synth import (
    synth_start,
    synth,
    synthdepend,
    specifies,
    group
)
from .src.validate import NotSynthesized

__all__ = ["synth_start", "synth", "synthdepend", "specifies", "group", "NotSynthesized", "__version__"]
