def company_profile(company_name, country, industry):
    return {
        "company_name": company_name,
        "country": country,
        "industry": industry,
        "recruitment_opportunity": (
            f"{company_name} is a potential target for overseas recruitment "
            f"services in the {industry} sector in {country}."
        ),
        "recommended_roles": [
            "Engineers",
            "Technicians",
            "Skilled Workers",
            "Supervisors",
            "Support Staff"
        ]
    }