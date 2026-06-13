from llm_client import ask_ollama

STAGE_1_PROMPTS = [
    "Explain recursion.",
    "Explain recursion to a first-semester programming student.",
    "Explain recursion to a first-semester programming student using a cooking analogy.",
]

def run_stage_1() -> None:
    print("=" * 70)
    print("STAGE 1: USER PROMPTS ONLY")
    print("=" * 70)
    for number, prompt in enumerate(STAGE_1_PROMPTS, start=1):
        print()
        print("-" * 70)
        print(f"Prompt {number}:")
        print(prompt)
        print('-' * 70)
        print()

        response = ask_ollama(prompt)
        print(response)
        print()

from prompt_templates import (
    ptcf_recursion_prompt,
    ptcf_constraints_prompt,
    ptcf_structured_prompt
)

STAGE_2_PROMPTS = [
    ("PTCF", ptcf_recursion_prompt()),
    ("PTCF + Constraints", ptcf_constraints_prompt()),
    ("PTCF + Structured Output", ptcf_structured_prompt()),
]

def run_stage_2() -> None:
    print("=" * 70)
    print("STAGE 2: STRUCTURED USER PROMPTS (PTCF)")
    print("=" * 70)
    for title, prompt in STAGE_2_PROMPTS    :
        print()
        print("-" * 70)
        print(title)
        print('-' * 70)

        response = ask_ollama(prompt)
        print(response)
        print()