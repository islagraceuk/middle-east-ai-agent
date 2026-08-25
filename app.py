import streamlit as st
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), "agent"))

from importlib.machinery import SourceFileLoader

agent_module = SourceFileLoader(
    "master_agent",
    os.path.join(
        os.path.dirname(__file__),
        "agent",
        "master agent.py"
    )
).load_module()

MasterAgent = agent_module.MasterAgent


st.set_page_config(
    page_title="Middle East AI Agent",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 Middle East AI Agent")
st.write("AI-powered B2B Recruitment & Lead Research Assistant")

agent = MasterAgent()

command = st.selectbox(
    "Select an operation",
    [
        "Company Profile",
        "Recruitment Analysis",
        "B2B Strategy",
        "Web Research",
        "Website Analysis",
        "Lead Research",
        "Lead Analysis"
    ]
)

if command == "Company Profile":

    company = st.text_input("Company Name")
    country = st.text_input("Country")
    industry = st.text_input("Industry")

    if st.button("Research Company"):

        if company and country and industry:

            result = agent.company_research(
                company,
                country,
                industry
            )

            st.markdown(result)

        else:
            st.warning("Please enter Company, Country and Industry.")


elif command == "Recruitment Analysis":

    requirement = st.text_area(
        "Enter manpower requirement",
        height=200
    )

    if st.button("Analyze Requirement"):

        if requirement:

            result = agent.recruitment_analysis(
                requirement
            )

            st.markdown(result)

        else:
            st.warning("Please enter the job requirement.")


elif command == "B2B Strategy":

    query = st.text_area(
        "Enter company or market",
        height=150
    )

    if st.button("Generate B2B Strategy"):

        if query:

            result = agent.b2b_strategy(query)

            st.markdown(result)

        else:
            st.warning("Please enter a company or market.")


elif command == "Web Research":

    query = st.text_input("Search Query")

    if st.button("Research"):

        if query:

            result = agent.web_research(query)

            st.markdown(result)

        else:
            st.warning("Please enter a search query.")


elif command == "Website Analysis":

    url = st.text_input("Website URL")

    if st.button("Analyze Website"):

        if url:

            result = agent.website_analysis(url)

            st.markdown(result)

        else:
            st.warning("Please enter a website URL.")


elif command == "Lead Research":

    query = st.text_area(
        "Enter lead research query",
        height=150
    )

    if st.button("Find Leads"):

        if query:

            result = agent.lead_research(query)

            st.markdown(result)

        else:
            st.warning("Please enter a search query.")


elif command == "Lead Analysis":

    query = st.text_area(
        "Company | Website | Country | Industry",
        height=150
    )

    if st.button("Analyze Lead"):

        if query:

            result = agent.lead_analysis(query)

            st.markdown(result)

        else:
            st.warning(
                "Please enter Company | Website | Country | Industry"
            )