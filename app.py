import os
from pathlib import Path
from typing import List

import streamlit as st
from dotenv import load_dotenv

from chatbot import get_service_list
from proposal_engine import generate_proposal
from rate_engine import recommend_rate

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")

st.set_page_config(
    page_title="Freelancer Rate and Proposal Chatbot",
    page_icon="💼",
    layout="wide",
)

SERVICE_LIST = get_service_list()


def copy_button_html(element_id: str) -> None:
    button_id = f"copy-button-{element_id}"
    html = f"""
    <div>
        <button id='{button_id}' style='padding: 10px 18px; margin-bottom: 10px; background-color:#2563eb; color:white; border:none; border-radius:6px; cursor:pointer;'>Copy proposal</button>
        <script>
            const button = document.getElementById('{button_id}');
            button.addEventListener('click', () => {{
                const text = document.getElementById('{element_id}').value;
                navigator.clipboard.writeText(text).then(() => {{
                    button.innerText = 'Copied!';
                    setTimeout(() => button.innerText = 'Copy proposal', 1400);
                }});
            }});
        </script>
    </div>
    """
    st.components.v1.html(html, height=70)


def show_rate_results(results: dict) -> None:
    st.markdown("### Market Rate Recommendation")
    st.write(f"**Experience Level:** {results['experience_level']}")
    st.write(f"**Market Rate Range:** {results['market_rate_range']}")
    st.write(f"**Recommended Rate:** {results['recommended_rate']}")
    st.write(f"**Average Duration:** {results['average_duration']}")

    st.markdown("### Recommendation Details")
    st.info(results["recommendation_reason"])

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**Deliverables**")
        for item in results["deliverables"]:
            st.write(f"- {item}")

    with col2:
        st.markdown("**Client Expectations**")
        for item in results["client_expectations"]:
            st.write(f"- {item}")

    st.markdown("### Red Flags to Watch")
    for red_flag in results["red_flags"]:
        st.warning(red_flag)


def build_input_section(mode: str) -> dict:
    if mode == "Set My Rates":
        service = st.selectbox("Select service", SERVICE_LIST)
        years = st.number_input("Years of experience", min_value=0.0, max_value=50.0, step=0.5, format="%f")
        portfolio = st.selectbox("Portfolio strength", ["Weak", "Average", "Strong"])
        projects = st.number_input("Number of projects completed", min_value=0, max_value=500, step=1)
        market = st.text_input("Target market / client type", "Freelance marketplace, startups, agencies")
        return {
            "service": service,
            "years": years,
            "portfolio": portfolio,
            "projects": projects,
            "market": market,
        }

    service = st.selectbox("Select service", SERVICE_LIST)
    client_name = st.text_input("Client name")
    project_description = st.text_area("Project description", height=140)
    budget = st.text_input("Project budget")
    timeline = st.text_input("Desired timeline")
    special_requirements = st.text_area("Special requirements or preferences", height=100)
    return {
        "service": service,
        "client_name": client_name,
        "project_description": project_description,
        "budget": budget,
        "timeline": timeline,
        "special_requirements": special_requirements,
    }


def main() -> None:
    st.title("Freelancer Rate and Proposal Chatbot")
    st.write("Use AI-driven guidance to set competitive freelance rates and create persuasive client proposals.")

    mode = st.sidebar.radio("Select mode", ["Set My Rates", "Write a Proposal"])
    st.sidebar.markdown("---")
    st.sidebar.write("Built for freelancers who want better pricing and proposal clarity.")

    user_inputs = build_input_section(mode)
    action_label = "Create Recommendation" if mode == "Set My Rates" else "Generate Proposal"

    if st.button(action_label):
        try:
            if mode == "Set My Rates":
                if user_inputs["years"] < 0:
                    raise ValueError("Experience cannot be negative.")
                if not user_inputs["market"].strip():
                    raise ValueError("Target market is required.")
                results = recommend_rate(
                    service_name=user_inputs["service"],
                    experience_years=user_inputs["years"],
                    portfolio_strength=user_inputs["portfolio"],
                    projects_completed=user_inputs["projects"],
                    target_market=user_inputs["market"],
                )
                show_rate_results(results)
            else:
                if not GEMINI_API_KEY:
                    st.error("Gemini API key is missing. Add GEMINI_API_KEY to your .env file.")
                    return
                proposal = generate_proposal(
                    api_key=GEMINI_API_KEY,
                    service=user_inputs["service"],
                    client_name=user_inputs["client_name"],
                    project_description=user_inputs["project_description"],
                    budget=user_inputs["budget"],
                    timeline=user_inputs["timeline"],
                    special_requirements=user_inputs["special_requirements"],
                )
                st.markdown("### Generated Proposal")
                st.text_area("Proposal editor", value=proposal, height=420, key="proposal_text")
                copy_button_html("proposal_text")
        except Exception as error:
            st.error(str(error))


if __name__ == "__main__":
    main()
