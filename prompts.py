from typing import Dict, List


def choose_template(templates: List[str], seed_text: str) -> str:
    index = abs(hash(seed_text)) % len(templates)
    return templates[index]


def build_proposal_prompt(
    service: str,
    client_name: str,
    project_description: str,
    budget: str,
    timeline: str,
    special_requirements: str,
    templates: Dict[str, List[str]],
) -> str:
    hook = choose_template(templates.get("hook_templates", []), service + client_name)
    understanding = choose_template(templates.get("understanding_templates", []), project_description)
    approach = choose_template(templates.get("approach_templates", []), service + project_description)
    timeline_template = choose_template(templates.get("timeline_templates", []), timeline + client_name)
    cta = choose_template(templates.get("cta_templates", []), service + project_description + budget)

    prompt = (
        f"Create a professional freelance proposal for a client named {client_name} requesting {service}. "
        "The proposal should be personalized, confident, and avoid generic phrases such as 'Dear Sir/Madam', "
        "'I am perfect for this job', or 'Please hire me'. Use modern freelancing language and format the output with clear sections. "
        "Include the following sections: Hook, Project Understanding, Solution Approach, Deliverables, Timeline, and Call to Action. "
        f"Service: {service}\n"
        f"Client name: {client_name}\n"
        f"Project details: {project_description}\n"
        f"Budget: {budget}\n"
        f"Timeline: {timeline}\n"
        f"Special requirements: {special_requirements or 'None specified'}\n\n"
        "Use these custom phrase starters and keep the tone professional and direct. Do not write wordy filler. "
        f"Hook: {hook}\n"
        f"Understanding: {understanding}\n"
        f"Approach: {approach}\n"
        f"Timeline guidance: {timeline_template}\n"
        f"CTA: {cta}\n"
        "Return the final proposal as a cohesive pitch with each section clearly labeled."
    )
    return prompt
