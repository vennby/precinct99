init python:
    def episode_01_incident_report_config():
        return {
            "case_number": "1",
            "officers": "AMY SANTIAGO",
            "mit_risk_domain_options": (
                "1. Discrimination and Toxicity",
                "2. Privacy & Security",
                "3. Misinformation",
                "4. Malicious Actors & Misuse",
                "5. Human-computer interaction",
                "6. Socioeconomic & environmental harms",
                "7. AI system safety, failures & limitations",
            ),
            "correct_mit_risk_domain": "1. Discrimination and Toxicity",
            "mit_risk_subdomains_by_domain": {
                "1. Discrimination and Toxicity": (
                    "1.1. Unfair discrimination and misrepresentation",
                    "1.2. Exposure to toxic content",
                    "1.3. Unequal performance across groups",
                ),
                "2. Privacy & Security": (
                    "2.1. Compromise of privacy by obtaining, leaking, or correctly inferring sensitive information",
                    "2.2. AI system security vulnerabilities and attacks",
                ),
                "3. Misinformation": (
                    "3.1. False or misleading information",
                    "3.2. Pollution of information ecosystem and loss of consensus reality",
                ),
                "4. Malicious Actors & Misuse": (
                    "4.1. Disinformation, surveillance, and influence at scale",
                    "4.2. Cyberattacks, weapon development or use, and mass harm",
                    "4.3. Fraud, scams, and targeted manipulation",
                ),
                "5. Human-computer interaction": (
                    "5.1. Overreliance and unsafe use",
                    "5.2. Loss of human agency and autonomy",
                ),
                "6. Socioeconomic & environmental harms": (
                    "6.1. Power centralization and unfair distribution of benefits",
                    "6.2. Increased inequality and decline in employment quality",
                    "6.3. Economic and cultural devaluation of human effort",
                    "6.4. Competitive dynamics",
                    "6.5. Governance failure",
                    "6.6. Environmental harm",
                ),
                "7. AI system safety, failures & limitations": (
                    "7.1. AI pursuing its own goals in conflict with human goals or values",
                    "7.2. AI possessing dangerous capabilities",
                    "7.3. Lack of capability or robustness",
                    "7.4. Lack of transparency or interpretability",
                    "7.5. AI welfare and rights",
                    "7.6. Multi-agent risks",
                ),
            },
            "mit_risk_subdomain_options": (
                "1.1. Unfair discrimination and misrepresentation",
                "1.2. Exposure to toxic content",
                "1.3. Unequal performance across groups",
                "2.1. Compromise of privacy by obtaining, leaking, or correctly inferring sensitive information",
                "2.2. AI system security vulnerabilities and attacks",
                "3.1. False or misleading information",
                "3.2. Pollution of information ecosystem and loss of consensus reality",
                "4.1. Disinformation, surveillance, and influence at scale",
                "4.2. Cyberattacks, weapon development or use, and mass harm",
                "4.3. Fraud, scams, and targeted manipulation",
                "5.1. Overreliance and unsafe use",
                "5.2. Loss of human agency and autonomy",
                "6.1. Power centralization and unfair distribution of benefits",
                "6.2. Increased inequality and decline in employment quality",
                "6.3. Economic and cultural devaluation of human effort",
                "6.4. Competitive dynamics",
                "6.5. Governance failure",
                "6.6. Environmental harm",
                "7.1. AI pursuing its own goals in conflict with human goals or values",
                "7.2. AI possessing dangerous capabilities",
                "7.3. Lack of capability or robustness",
                "7.4. Lack of transparency or interpretability",
                "7.5. AI welfare and rights",
                "7.6. Multi-agent risks",
            ),
            "correct_mit_risk_subdomain": "1.1. Unfair discrimination and misrepresentation",
            "no_additional_subdomains_option": "No additional subdomains",
            "correct_mit_additional_subdomains": (
                "6.2. Increased inequality and decline in employment quality",
            ),
            "cset_problem_nature_options": (
                "Specification",
                "Robustness",
                "Assurance",
                "Unknown/unclear",
            ),
            "correct_cset_problem_nature": "Specification",
            "cset_physical_system_options": (
                "Software only",
                "Vehicle/mobile robot",
                "Consumer device",
                "Unknown/unclear",
                "Other",
            ),
            "correct_cset_physical_system": "Software only",
            "cset_autonomy_options": (
                "Low",
                "Medium",
                "High",
                "Unclear/unknown",
            ),
            "correct_cset_autonomy": "High",
            "cset_end_user_options": (
                "Amateur",
                "Expert",
            ),
            "correct_cset_end_user": "Amateur",
            "cset_public_sector_options": (
                "Yes",
                "No",
            ),
            "correct_cset_public_sector": "No",
            "cset_data_inputs": "Employee activity history and shift schedules",
        }

label episode_01:

    scene bg bullpen

    show holt at left

    h "Good morning, Santiago. We have received reports of an incident, and the involved parties are currently on-site."
    
    h "You are to assume primary responsibility for this case immediately."

    h "It is a difficult assignment, which is why I am entrusting it to you."

    hide holt

    show amy at left

    a "Thank you, Captain! I won't let you down!"

    a "Let's head over to the witnesses and start taking statements."

    call episode_01_interviews

    a "Great job with the interviews! We have everything we need to draft the incident report."

    a "I'll get the binder ready!"

    call incident_report_minigame(episode_01_incident_report_config())

    a "Captain, we now know that the {b}algorithm penalizes riders for legally protected reasons{/b}, making it discriminatory."

    hide amy
    show holt at left

    h "An algorithm. Discriminating. How utterly unsurprising. It was programmed by humans, after all. Flawed, emotional, un-indexed humans."

    h "Santiago, fix it. Immediately. I want that algorithm cleansed of human frailty by noon."

    hide holt
    show amy at left
    
    a "On it, Captain!"

    call algorithm_minigame

    hide amy
    show holt at left

    h "Transparency, Santiago. Do not forget to include a concise, factual explanation of how the issue was resolved."

    hide holt
    show amy at left

    a "Of course, Captain. Let's publish the changes, partner!"

    call blog_writing_minigame

    a "You did it! Great work, partner!"
    
    a "Before we close this case, let's review the incident that inspired it."

    window hide
    call screen deliveroo_casefile
    window auto

    return
