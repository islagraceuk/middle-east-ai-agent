print("Lead Research: READY")
print("Lead Analysis: READY")
import os
from dotenv import load_dotenv
from google import genai

from tools.memory.memory import Memory
from tools.company_tool import company_profile
from tools.web_research import web_search
from tools.website_reader import read_website

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing from .env")

client = genai.Client(api_key=api_key)


class MasterAgent:

    def __init__(self):
        self.name = "Middle East AI Master Agent"
        self.memory = Memory()

    # ==================================================
    # COMPANY RESEARCH
    # ==================================================

    def company_research(self, company, country, industry):

        result = company_profile(
            company,
            country,
            industry
        )

        return f"""
Company Research

Company: {result['company_name']}
Country: {result['country']}
Industry: {result['industry']}

Recruitment Opportunity:
{result['recruitment_opportunity']}

Potential Roles:
{chr(10).join("- " + role for role in result['recommended_roles'])}
"""

    # ==================================================
    # RECRUITMENT ANALYSIS
    # ==================================================

    def recruitment_analysis(self, requirement):

        prompt = f"""
You are a professional overseas recruitment consultant
working for Seasons Enterprises.

Analyze this manpower requirement:

{requirement}

Provide:

1. Job Title
2. Required Skills
3. Required Experience
4. Education / Qualifications
5. Suggested Candidate Profile
6. Screening Questions
7. Recruitment Risks
8. Documents Normally Required
9. Suggested Sourcing Strategy
10. Trade Test Recommendations
11. Suggested Interview Process
12. Mobilization Considerations

Do not invent legal requirements.

If a legal, visa, embassy, government or regulatory
requirement is uncertain, clearly write:
"Verification Required."

Use practical recruitment language.
"""

        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=prompt
        )

        return response.text

    # ==================================================
    # B2B STRATEGY
    # ==================================================

    def b2b_strategy(self, company_or_market):

        prompt = f"""
You are a B2B Business Development specialist
for Seasons Enterprises, an overseas manpower
recruitment company based in Pakistan.

Analyze:

{company_or_market}

Provide:

1. Potential Hiring Industries
2. Potential Manpower Requirements
3. Ideal Decision Makers
4. Target Job Titles
5. Outreach Strategy
6. LinkedIn Search Strategy
7. Boolean Search Strings
8. Suggested Email Approach
9. LinkedIn Outreach Message
10. Follow-up Strategy
11. Recruitment Value Proposition
12. Partnership Opportunities
13. Lead Qualification Criteria

Use practical business language.

Do not invent specific hiring activity unless
supported by available information.
"""

        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=prompt
        )

        return response.text

    # ==================================================
    # WEB RESEARCH
    # ==================================================

    def web_research(self, query):

        results = web_search(query)

        if not results:
            print("\nNo web results found.")
            return

        print("\n==========================================")
        print("           WEB RESEARCH RESULTS")
        print("==========================================\n")

        for index, result in enumerate(results, 1):

            if "error" in result:
                print("ERROR:", result["error"])
                continue

            print(f"{index}. {result['title']}")
            print(f"   {result['url']}")

            if result.get("snippet"):
                print(f"   {result['snippet']}")

            print()

    # ==================================================
    # WEBSITE ANALYSIS
    # ==================================================

    def website_analysis(self, url):

        print("\nReading website...")

        website_text = read_website(url)

        if not website_text:
            print("Could not read the website.")
            return

        if website_text.startswith("Website reading error:"):
            print(website_text)
            return

        prompt = f"""
You are a professional B2B overseas recruitment
research analyst working for Seasons Enterprises.

Analyze the following company website content:

{website_text}

Create a structured company research report.

Provide:

1. Company Name
2. Country / Location
3. Industry
4. Main Business Activities
5. Projects or Services
6. Possible Manpower Requirements
7. Potential Recruitment Opportunity
8. Likely Hiring Departments
9. Suggested Decision Makers
10. Target Job Titles
11. B2B Outreach Approach
12. Important Notes
13. Source Website

Rules:

- Do not invent information.
- Only use information supported by the website.
- If information is unavailable, write "Not found".
- Clearly separate facts from recruitment assessment.
"""

        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=prompt
        )

        print("\n==========================================")
        print("       COMPANY WEBSITE ANALYSIS")
        print("==========================================\n")

        print(response.text)

    # ==================================================
    # LEAD RESEARCH
    # ==================================================

    def lead_research(self, query):

        print("\nSearching for recruitment leads...")

        results = web_search(query)

        if not results:
            print("\nNo lead results found.")
            return

        print("\n==========================================")
        print("          RECRUITMENT LEAD RESEARCH")
        print("==========================================\n")

        for index, result in enumerate(results, 1):

            if "error" in result:
                print("ERROR:", result["error"])
                continue

            print(f"{index}. {result['title']}")
            print(f"   {result['url']}")

            if result.get("snippet"):
                print(f"   {result['snippet']}")

            print()

    # ==================================================
    # LEAD ANALYSIS
    # ==================================================

    def lead_analysis(self, information):

        prompt = f"""
You are a Senior B2B Lead Research Analyst
working for Seasons Enterprises.

Analyze this potential recruitment lead:

{information}

Create a practical lead qualification report.

Provide:

1. Company Name
2. Website
3. Country
4. Industry
5. Main Business Activities
6. Saudi Arabia / Middle East Connection
7. Possible Manpower Requirements
8. Potential Job Roles
9. Possible Hiring Departments
10. Target Decision Makers
11. Target Job Titles
12. Recruitment Opportunity for Seasons Enterprises
13. Lead Priority
    - HIGH
    - MEDIUM
    - LOW
14. Why Seasons Enterprises Should Contact This Company
15. Recommended B2B Approach
16. LinkedIn Search Strategy
17. Boolean Search String
18. First Outreach Message
19. Follow-up Message
20. Verification / Red Flags
21. Recommended Next Action

Important:

- Do not invent names of employees.
- Do not invent phone numbers or email addresses.
- Do not claim that a company is currently hiring unless there is evidence.
- Separate verified facts from reasonable recruitment opportunities.
- If something is unknown, write "Not found".
"""

        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=prompt
        )

        print("\n==========================================")
        print("             LEAD ANALYSIS")
        print("==========================================\n")

        print(response.text)

    # ==================================================
    # GENERAL AI
    # ==================================================

    def general_ai(self, task):

        memories = self.memory.get_all()

        memory_text = "\n".join(
            item["content"]
            for item in memories
        )

        prompt = f"""
You are the Middle East AI Master Agent
for Seasons Enterprises.

Previous user information:
{memory_text}

Current request:
{task}

Use previous memory when relevant.

You specialize in:

- Overseas recruitment
- Manpower sourcing
- Middle East markets
- B2B business development
- Employer acquisition
- Recruitment operations
- Candidate screening
- Company research
- LinkedIn outreach
- Business research
- Recruitment strategy
- Job requirement analysis
- Lead generation
- Lead qualification

Give practical and professional answers.
"""

        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=prompt
        )

        return response.text

    # ==================================================
    # MASTER ROUTER
    # ==================================================

    def run(self, task):

        self.memory.save({
            "type": "user_task",
            "content": task
        })

        lower_task = task.lower().strip()

        # COMPANY PROFILE
        if lower_task.startswith("company profile"):

            parts = task.split("|")

            if len(parts) == 4:

                company = parts[1].strip()
                country = parts[2].strip()
                industry = parts[3].strip()

                result = self.company_research(
                    company,
                    country,
                    industry
                )

                print(result)
                return

            print(
                "Format: company profile | Company | Country | Industry"
            )
            return

        # RECRUITMENT ANALYSIS
        if lower_task.startswith("recruitment analysis"):

            parts = task.split("|", 1)

            if len(parts) == 2:

                result = self.recruitment_analysis(
                    parts[1].strip()
                )

                print(result)
                return

            print(
                "Format: recruitment analysis | Job requirement"
            )
            return

        # B2B STRATEGY
        if lower_task.startswith("b2b strategy"):

            parts = task.split("|", 1)

            if len(parts) == 2:

                result = self.b2b_strategy(
                    parts[1].strip()
                )

                print(result)
                return

            print(
                "Format: b2b strategy | Company / Market"
            )
            return

        # WEB RESEARCH
        if lower_task.startswith("web research"):

            parts = task.split("|", 1)

            if len(parts) == 2:

                self.web_research(
                    parts[1].strip()
                )

                return

            print(
                "Format: web research | Search query"
            )
            return

        # WEBSITE ANALYSIS
        if lower_task.startswith("website analysis"):

            parts = task.split("|", 1)

            if len(parts) == 2:

                self.website_analysis(
                    parts[1].strip()
                )

                return

            print(
                "Format: website analysis | Website URL"
            )
            return

        # LEAD RESEARCH
        if lower_task.startswith("lead research"):

            parts = task.split("|", 1)

            if len(parts) == 2:

                self.lead_research(
                    parts[1].strip()
                )

                return

            print(
                "Format: lead research | Search query"
            )
            return

        # LEAD ANALYSIS
        if lower_task.startswith("lead analysis"):

            parts = task.split("|", 1)

            if len(parts) == 2:

                self.lead_analysis(
                    parts[1].strip()
                )

                return

            print(
                "Format: lead analysis | Company | Website | Country | Industry"
            )
            return

        # GENERAL AI
        result = self.general_ai(task)

        print(result)


# ==================================================
# START MASTER AGENT
# ==================================================

if __name__ == "__main__":

    agent = MasterAgent()

    print()
    print("==========================================")
    print("       MIDDLE EAST AI AGENT")
    print("==========================================")
    print("Gemini AI: READY")
    print("Memory: READY")
    print("Company Research: READY")
    print("Recruitment Analysis: READY")
    print("B2B Strategy: READY")
    print("Web Research: READY")
    print("Website Analysis: READY")
    print("Lead Research: READY")
    print("Lead Analysis: READY")
    print()
    print("Commands:")
    print("company profile | Company | Country | Industry")
    print("recruitment analysis | Job requirement")
    print("b2b strategy | Company / Market")
    print("web research | Search query")
    print("website analysis | Website URL")
    print("lead research | Search query")
    print("lead analysis | Company | Website | Country | Industry")
    print("Type 'exit' to stop.")
    print("==========================================")

    while True:

        task = input("You: ")

        if task.lower().strip() == "exit":
            print("Agent stopped.")
            break

        try:

            agent.run(task)

        except Exception as error:

            print()
            print("ERROR:")
            print(error)
            print()