"""Configuration for agentic design patterns demo."""

import os
from groq import Groq
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Groq API configuration
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise ValueError(
        "GROQ_API_KEY not set in environment. Please create a .env file with GROQ_API_KEY=your_key_here"
    )

# Model selection: fixed to openai/gpt-oss-120b for consistent methodology testing
GROQ_MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")

# Initialize Groq client
groq_client = Groq(api_key=GROQ_API_KEY)

# Configuration constants
MAX_ITERATIONS = int(os.getenv("MAX_ITERATIONS", 5))
MAX_TOKENS = int(os.getenv("MAX_TOKENS", 500))
TEMPERATURE = float(os.getenv("TEMPERATURE", 0.7))
