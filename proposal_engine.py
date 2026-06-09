import json
from pathlib import Path
from typing import Dict, List, Optional

import google.generativeai as genai

from prompts import build_proposal_prompt

TEMPLATES_FILE = Path(__file__).resolve().parent / "data" / "proposal_templates.json"


def load_templates() -> Dict[str, List[str]]:
    try:
        with open(TEMPLATES_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        raise FileNotFoundError(f"Proposal templates file not found: {TEMPLATES_FILE}")
    except json.JSONDecodeError as error:
        raise ValueError(f"Invalid JSON format in {TEMPLATES_FILE}: {error}")


def generate_proposal(
    api_key: str,
    service: str,
    client_name: str,
    project_description: str,
    budget: str,
    timeline: str,
    special_requirements: str,
) -> str:
    if not api_key:
        raise ValueError("Missing Gemini API key.")
    if not all([service.strip(), client_name.strip(), project_description.strip(), budget.strip(), timeline.strip()]):
        raise ValueError("All required proposal fields must be filled.")

    templates = load_templates()
    prompt = build_proposal_prompt(
        service=service,
        client_name=client_name,
        project_description=project_description,
        budget=budget,
        timeline=timeline,
        special_requirements=special_requirements,
        templates=templates,
    )

    try:
        genai.configure(api_key=api_key)
        response = genai.generate_text(
            model="gemini-1.0",
            prompt=prompt,
            temperature=0.25,
            max_output_tokens=520,
        )
        return getattr(response, "text", "") or (response.generations[0].text if response.generations else "")
    except Exception as error:
        message = str(error)
        if "401" in message or "invalid" in message.lower() or "expired" in message.lower():
            raise ValueError(
                "Gemini API key is invalid or expired. Please update GEMINI_API_KEY in your .env file and restart the app."
            )
        raise RuntimeError(f"Gemini API request failed: {error}")
