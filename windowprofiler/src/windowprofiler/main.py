#!/usr/bin/env python
import sys
import warnings
from dotenv import load_dotenv
import os

from datetime import datetime

from windowprofiler.crew import Windowprofiler

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

assignment = 'Write a python program that uses Monte Carlo method to calculate outcome of an unfair coin'

load_dotenv(override=True)

print(os.getenv('OPENAI_API_KEY'))

def run():
    """
    Run the crew.
    """
    inputs = {
        'assignment': assignment,
    }

    result = Windowprofiler().crew().kickoff(inputs=inputs)
    print(result.raw)
