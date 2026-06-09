from typing import Dict, List, Tuple

from chatbot import get_service_data


def determine_experience_level(years_experience: float) -> str:
    if years_experience < 0:
        raise ValueError("Experience years cannot be negative.")
    if years_experience < 1:
        return "Beginner"
    if years_experience <= 3:
        return "Intermediate"
    return "Expert"


def parse_rate_range(rate_range: str) -> Tuple[int, int]:
    parts = [part.strip().replace("$", "") for part in rate_range.split("-")]
    if len(parts) != 2:
        raise ValueError("Rate range must follow the format 'low-high'.")
    low, high = int(float(parts[0])), int(float(parts[1]))
    if low > high:
        low, high = high, low
    return low, high


def format_rate(amount: int) -> str:
    return f"${amount:,}"


def estimate_recommended_rate(low: int, high: int, experience_level: str, portfolio_strength: str) -> int:
    midpoint = (low + high) // 2
    if experience_level == "Beginner":
        if portfolio_strength == "Weak":
            return low
        if portfolio_strength == "Average":
            return midpoint
        return max(midpoint, int(high * 0.85))
    if experience_level == "Intermediate":
        if portfolio_strength == "Weak":
            return int(low + (midpoint - low) * 0.6)
        if portfolio_strength == "Average":
            return midpoint
        return int(low + (high - low) * 0.75)
    if portfolio_strength == "Weak":
        return int(low + (midpoint - low) * 0.5)
    if portfolio_strength == "Average":
        return midpoint
    return high


def get_market_rate_range(service_data: Dict[str, str], experience_level: str) -> str:
    if experience_level == "Beginner":
        rate_range = service_data["beginner_rate"]
    elif experience_level == "Intermediate":
        rate_range = service_data["intermediate_rate"]
    else:
        rate_range = service_data["expert_rate"]
    low, high = parse_rate_range(rate_range)
    return f"{format_rate(low)} - {format_rate(high)}"


def recommend_rate(
    service_name: str,
    experience_years: float,
    portfolio_strength: str,
    projects_completed: int,
    target_market: str,
) -> Dict[str, object]:
    service_data = get_service_data(service_name)
    if service_data is None:
        raise ValueError(f"Service not found: {service_name}")
    experience_level = determine_experience_level(experience_years)
    rate_key = "beginner_rate" if experience_level == "Beginner" else "intermediate_rate" if experience_level == "Intermediate" else "expert_rate"
    low, high = parse_rate_range(service_data[rate_key])
    recommended_amount = estimate_recommended_rate(low, high, experience_level, portfolio_strength)
    recommended_amount = max(low, min(recommended_amount, high))
    reason = (
        f"Your profile matches a {experience_level.lower()} {service_data['service_name']} freelancer. "
        f"Based on {projects_completed} completed projects and a {portfolio_strength.lower()} portfolio, "
        f"your rate should stay within the established range for your market."
    )
    if experience_level == "Expert" and portfolio_strength == "Strong":
        reason = (
            f"As an expert with a strong portfolio, you can position yourself at the premium end of the {service_data['service_name']} market. "
            "This rate supports higher expectations and strategic value delivery."
        )
    return {
        "service_name": service_data["service_name"],
        "experience_level": experience_level,
        "market_rate_range": get_market_rate_range(service_data, experience_level),
        "recommended_rate": f"{format_rate(recommended_amount)}",
        "recommendation_reason": reason,
        "client_expectations": service_data.get("expectations", []),
        "deliverables": service_data.get("deliverables", []),
        "average_duration": service_data.get("average_duration", "N/A"),
        "red_flags": service_data.get("red_flags", []),
        "target_market": target_market,
    }
