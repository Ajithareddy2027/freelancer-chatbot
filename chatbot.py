import json
from pathlib import Path
from typing import Any, Dict, List, Optional

DATA_DIR = Path(__file__).resolve().parent / "data"


def load_json_file(file_name: str) -> Any:
    file_path = DATA_DIR / file_name
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        raise FileNotFoundError(f"Knowledge base file not found: {file_path}")
    except json.JSONDecodeError as error:
        raise ValueError(f"Invalid JSON format in {file_path}: {error}")


def get_service_list() -> List[str]:
    services = load_json_file("rates.json")
    return [item["service_name"] for item in services if "service_name" in item]


def get_service_data(service_name: str) -> Optional[Dict[str, Any]]:
    services = load_json_file("rates.json")
    for service in services:
        if service.get("service_name", "").strip().lower() == service_name.strip().lower():
            return service
    return None
