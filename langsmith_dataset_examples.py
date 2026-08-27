"""
LangSmith Dataset: Media Intelligence Editorial Scoring
========================================================
21 examples extracted from 7 real Media Intelligence Agent reports.
Each example = one outlet analysis (target or competitor).
Source reports: Die Zeit, BBC News, Al Jazeera, Financial Times,
                Le Monde, Der Spiegel, Reuters (2026-08-22)

Dataset structure:
  inputs  → outlet_name, outlet_type, context_summary
  outputs → scores dict (6 dimensions + overall), rationale per dimension

Notes:
  - Le Monde report had evaluation parse failures: rationales are None
    but scores are valid. These examples are still usable for score-based eval.
  - Scores are on a 1–5 scale.
  - Alpha = Krippendorff's inter-rater agreement across 3 LLM evaluators.
  - Outlet types: TARGET (anchor) or COMPETITOR (auto-selected by system)
"""

EXAMPLES = [

    # ──────────────────────────────────────────────────
    # REPORT 1: Die Zeit (anchor) vs Der Spiegel, Süddeutsche Zeitung
    # ──────────────────────────────────────────────────
    {
        "inputs": {
            "outlet_name": "Die Zeit",
            "outlet_type": "TARGET",
            "competitors": ["Der Spiegel", "Süddeutsche Zeitung"],
            "context_summary": (
                "Die Zeit is a national weekly newspaper based in Hamburg, Germany, "
                "founded in 1946. It is regarded as one of Germany's newspapers of record, "
                "known for long-form articles, in-depth analysis, and investigative reporting "
                "on politics, culture, and society. Owned by the Zeit Publishing Company, "
                "independent of major political or commercial interests. "
                "Recent article volume: 3 (last 30d), 14 (90d), 20 (180d)."
            ),
        },
        "outputs": {
            "scores": {
                "editorial_independence": {"score": 4.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "coverage_breadth":       {"score": 4.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "audience_trust":         {"score": 4.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "investigative_capacity": {"score": 4.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "digital_positioning":    {"score": 4.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "competitive_diff":       {"score": 4.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "overall":                4.0,
            },
            "rationales": {
                "editorial_independence": (
                    "Die Zeit demonstrates a strong commitment to editorial independence, "
                    "characterized by a robust ownership structure and a reputation for quality "
                    "journalism, though it faces challenges in maintaining consistent coverage."
                ),
                "coverage_breadth": (
                    "Die Zeit is known for its in-depth reporting and broad range of topics, "
                    "although recent coverage appears to have declined."
                ),
                "audience_trust": (
                    "Die Zeit has a strong reputation for quality journalism and accuracy, "
                    "though recent declines in output may affect public perception."
                ),
                "investigative_capacity": (
                    "Die Zeit has a strong reputation for investigative journalism, supported by "
                    "a dedicated team and notable investigations, though recent output appears to "
                    "have declined."
                ),
                "digital_positioning": (
                    "Die Zeit has a strong digital and audio presence, particularly known for its "
                    "quality journalism and comprehensive reporting, though recent article output "
                    "appears to have declined."
                ),
                "competitive_diff": (
                    "Die Zeit differentiates itself through its intellectual rigor and comprehensive "
                    "analysis, establishing a strong brand identity in the German media landscape."
                ),
            },
            "market_position": "FOLLOWING",
            "trajectory": "STABLE",
        },
    },

    {
        "inputs": {
            "outlet_name": "Der Spiegel",
            "outlet_type": "COMPETITOR",
            "competitors": ["Die Zeit", "Süddeutsche Zeitung"],
            "context_summary": (
                "Der Spiegel is a weekly news magazine founded in 1947, based in Hamburg. "
                "One of the largest news magazines in Europe with ~724,000 weekly copies. "
                "Known for investigative journalism, holding power accountable. "
                "Founder Rudolf Augstein named a World Press Freedom Hero. "
                "Article volume: 8 (last 30d), 15 (90d), 20 (180d)."
            ),
        },
        "outputs": {
            "scores": {
                "editorial_independence": {"score": 4.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "coverage_breadth":       {"score": 4.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "audience_trust":         {"score": 4.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "investigative_capacity": {"score": 4.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "digital_positioning":    {"score": 4.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "competitive_diff":       {"score": 4.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "overall":                4.0,
            },
            "rationales": {
                "editorial_independence": (
                    "Der Spiegel maintains a strong reputation for editorial independence, bolstered "
                    "by its ownership structure and commitment to investigative journalism, though "
                    "some challenges exist in terms of commercial pressures."
                ),
                "coverage_breadth": (
                    "Der Spiegel is known for its breadth and depth of investigative journalism, "
                    "particularly in political and social issues, though recent coverage appears limited."
                ),
                "audience_trust": (
                    "Der Spiegel has a strong track record for accuracy and investigative journalism, "
                    "though recent output has decreased, which may impact public perception."
                ),
                "investigative_capacity": (
                    "Der Spiegel has a strong reputation for investigative journalism, supported by a "
                    "dedicated team and significant historical achievements, though recent output appears "
                    "to have declined."
                ),
                "digital_positioning": (
                    "Der Spiegel has a strong digital and audio presence, particularly in investigative "
                    "journalism, though recent output has been limited."
                ),
                "competitive_diff": (
                    "Der Spiegel maintains a strong editorial identity and brand strength through its "
                    "commitment to investigative journalism and critical analysis of power, distinguishing "
                    "itself from competitors."
                ),
            },
            "market_position": None,
            "trajectory": None,
        },
    },

    {
        "inputs": {
            "outlet_name": "Süddeutsche Zeitung",
            "outlet_type": "COMPETITOR",
            "competitors": ["Die Zeit", "Der Spiegel"],
            "context_summary": (
                "Süddeutsche Zeitung is a daily newspaper based in Munich, founded after WWII. "
                "One of Germany's largest and most influential dailies. Center-left editorial stance. "
                "Notable for Panama Papers investigation (Pulitzer Prize winner). "
                "Dedicated investigative unit. Article volume: 3 (last 30d), 7 (90d), 12 (180d)."
            ),
        },
        "outputs": {
            "scores": {
                "editorial_independence": {"score": 4.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "coverage_breadth":       {"score": 4.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "audience_trust":         {"score": 4.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "investigative_capacity": {"score": 5.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "digital_positioning":    {"score": 4.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "competitive_diff":       {"score": 4.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "overall":                4.17,
            },
            "rationales": {
                "editorial_independence": (
                    "Süddeutsche Zeitung maintains a strong editorial independence, bolstered by its "
                    "ownership structure and commitment to journalistic integrity, though it operates "
                    "within a center-left ideological framework."
                ),
                "coverage_breadth": (
                    "Süddeutsche Zeitung demonstrates a strong breadth and depth in its coverage, "
                    "particularly in investigative journalism and international reporting, though some "
                    "recent data gaps limit current assessments."
                ),
                "audience_trust": (
                    "Süddeutsche Zeitung has a strong track record for accuracy, transparency in "
                    "correction policies, and is generally perceived as a trusted source in Germany."
                ),
                "investigative_capacity": (
                    "Süddeutsche Zeitung is renowned for its world-class investigative journalism, "
                    "supported by a dedicated team and a history of significant investigations and awards, "
                    "including a Pulitzer Prize for the Panama Papers."
                ),
                "digital_positioning": (
                    "Süddeutsche Zeitung has a strong digital presence with high-quality content, a solid "
                    "podcast strategy, and significant social media engagement, though there are areas for "
                    "improvement in app functionality and newsletter strategy."
                ),
                "competitive_diff": (
                    "Süddeutsche Zeitung distinguishes itself through its strong editorial voice, "
                    "commitment to investigative journalism, and significant cultural impact in Germany."
                ),
            },
            "market_position": None,
            "trajectory": None,
        },
    },

    # ──────────────────────────────────────────────────
    # REPORT 2: BBC News (anchor) vs ITV News, Sky News
    # ──────────────────────────────────────────────────
    {
        "inputs": {
            "outlet_name": "BBC News",
            "outlet_type": "TARGET",
            "competitors": ["ITV News", "Sky News"],
            "context_summary": (
                "BBC News is the UK's public broadcaster news division, funded by the licence fee. "
                "Known for comprehensive global coverage and public service journalism. "
                "Faces political pressures and funding challenges. Strong investigative teams. "
                "Extensive international presence and digital/podcast presence."
            ),
        },
        "outputs": {
            "scores": {
                "editorial_independence": {"score": 3.67, "alpha": 0.94, "agreement": "HIGH"},
                "coverage_breadth":       {"score": 4.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "audience_trust":         {"score": 4.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "investigative_capacity": {"score": 4.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "digital_positioning":    {"score": 4.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "competitive_diff":       {"score": 4.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "overall":                3.95,
            },
            "rationales": {
                "editorial_independence": (
                    "BBC News maintains a strong level of editorial independence, though it faces "
                    "pressures from its funding model and political environment."
                ),
                "coverage_breadth": (
                    "BBC News offers extensive coverage across a wide range of topics with significant "
                    "international presence and investigative capacity, though it faces challenges in "
                    "funding and adapting to the evolving media landscape."
                ),
                "audience_trust": (
                    "BBC News is widely regarded for its commitment to accuracy and transparency, "
                    "though it faces challenges related to funding and public perception."
                ),
                "investigative_capacity": (
                    "BBC News demonstrates strong investigative journalism capacity through its dedicated "
                    "teams, significant investigations, and a history of awards, despite facing current "
                    "financial challenges."
                ),
                "digital_positioning": (
                    "BBC News maintains a strong digital and audio presence, leveraging its extensive "
                    "resources and reputation, but faces challenges in adapting to the evolving media landscape."
                ),
                "competitive_diff": (
                    "BBC News maintains a strong editorial voice and brand strength, distinguishing itself "
                    "with comprehensive global coverage and a commitment to public service journalism."
                ),
            },
            "market_position": None,
            "trajectory": None,
        },
    },

    {
        "inputs": {
            "outlet_name": "ITV News",
            "outlet_type": "COMPETITOR",
            "competitors": ["BBC News", "Sky News"],
            "context_summary": (
                "ITV News is the news division of ITV, a commercial UK broadcaster. "
                "Committed to quality journalism but operates under commercial ownership constraints. "
                "Known for domestic UK coverage and investigative reporting. "
                "Recent output has been limited relative to peers."
            ),
        },
        "outputs": {
            "scores": {
                "editorial_independence": {"score": 3.33, "alpha": 0.94, "agreement": "HIGH"},
                "coverage_breadth":       {"score": 3.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "audience_trust":         {"score": 4.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "investigative_capacity": {"score": 4.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "digital_positioning":    {"score": 3.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "competitive_diff":       {"score": 3.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "overall":                3.39,
            },
            "rationales": {
                "editorial_independence": (
                    "ITV News maintains a moderate level of editorial independence, with a commitment to "
                    "quality journalism but facing challenges from its ownership structure and commercial interests."
                ),
                "coverage_breadth": (
                    "ITV News demonstrates a commitment to quality journalism but has shown limited recent "
                    "output and coverage breadth, indicating a need for improvement in topic diversity and "
                    "investigative depth."
                ),
                "audience_trust": (
                    "ITV News has a strong track record for accuracy and a solid reputation, bolstered by "
                    "numerous awards and a commitment to transparency, though recent low output may raise "
                    "questions about its coverage breadth."
                ),
                "investigative_capacity": (
                    "ITV News demonstrates strong investigative journalism capacity, evidenced by a dedicated "
                    "team and multiple prestigious awards, although recent output suggests a potential shift in focus."
                ),
                "digital_positioning": (
                    "ITV News maintains a solid digital presence but has shown limited recent output and "
                    "engagement, suggesting room for improvement in its digital and audio strategy."
                ),
                "competitive_diff": (
                    "ITV News maintains a solid reputation for quality journalism but struggles with "
                    "distinctiveness in a crowded media landscape."
                ),
            },
            "market_position": None,
            "trajectory": None,
        },
    },

    {
        "inputs": {
            "outlet_name": "Sky News",
            "outlet_type": "COMPETITOR",
            "competitors": ["BBC News", "ITV News"],
            "context_summary": (
                "Sky News is a 24-hour news channel owned by News UK (part of Rupert Murdoch's News Corp). "
                "Known for timely reporting, exclusive content, and strong digital presence. "
                "Commercial ownership raises some editorial independence concerns. "
                "Strong coverage of sports, crime, and environmental issues."
            ),
        },
        "outputs": {
            "scores": {
                "editorial_independence": {"score": 3.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "coverage_breadth":       {"score": 4.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "audience_trust":         {"score": 4.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "investigative_capacity": {"score": 4.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "digital_positioning":    {"score": 4.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "competitive_diff":       {"score": 4.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "overall":                3.83,
            },
            "rationales": {
                "editorial_independence": (
                    "Sky News exhibits a moderate level of editorial independence, influenced by its "
                    "ownership structure and commercial interests while maintaining a reputation for "
                    "credible journalism."
                ),
                "coverage_breadth": (
                    "Sky News demonstrates a strong breadth and depth of coverage across various topics, "
                    "particularly in sports, crime, and environmental issues, while maintaining a notable "
                    "investigative capacity."
                ),
                "audience_trust": (
                    "Sky News demonstrates a strong track record for accuracy and transparency, bolstered "
                    "by industry recognition and a commitment to correction policies."
                ),
                "investigative_capacity": (
                    "Sky News demonstrates strong investigative journalism capacity with a dedicated team "
                    "and notable awards, although it may not reach the highest global standards."
                ),
                "digital_positioning": (
                    "Sky News demonstrates a strong digital and audio presence, leveraging its established "
                    "reputation and diverse platforms effectively."
                ),
                "competitive_diff": (
                    "Sky News differentiates itself through its consistent award recognition, a strong focus "
                    "on exclusive content, and a distinctive editorial voice that emphasizes timely reporting "
                    "on significant global issues."
                ),
            },
            "market_position": None,
            "trajectory": None,
        },
    },

    # ──────────────────────────────────────────────────
    # REPORT 3: Al Jazeera (anchor) vs BBC Arabic, France 24 Arabic
    # ──────────────────────────────────────────────────
    {
        "inputs": {
            "outlet_name": "Al Jazeera",
            "outlet_type": "TARGET",
            "competitors": ["BBC Arabic", "France 24 Arabic"],
            "context_summary": (
                "Al Jazeera is a Qatari state-funded international news network launched in 1996. "
                "Headquartered in Doha, Qatar. Known for coverage of Middle East, developing world, "
                "and underreported regions. Strong investigative capacity and global digital reach. "
                "Editorial independence partially compromised by state ownership."
            ),
        },
        "outputs": {
            "scores": {
                "editorial_independence": {"score": 2.33, "alpha": 0.94, "agreement": "HIGH"},
                "coverage_breadth":       {"score": 4.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "audience_trust":         {"score": 3.67, "alpha": 0.94, "agreement": "HIGH"},
                "investigative_capacity": {"score": 4.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "digital_positioning":    {"score": 4.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "competitive_diff":       {"score": 4.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "overall":                3.67,
            },
            "rationales": {
                "editorial_independence": (
                    "Al Jazeera's editorial independence is moderately compromised due to its government "
                    "funding and ownership by the Qatari state, which can influence its reporting."
                ),
                "coverage_breadth": (
                    "Al Jazeera provides broad and deep coverage of international issues, particularly "
                    "from the Middle East and developing countries, with a strong investigative capacity "
                    "and diverse range of topics."
                ),
                "audience_trust": (
                    "Al Jazeera is generally trusted for its in-depth reporting and unique perspectives, "
                    "though its Qatari government funding raises some concerns about impartiality."
                ),
                "investigative_capacity": (
                    "Al Jazeera has a strong investigative journalism capacity, demonstrated by its "
                    "dedicated teams, significant global reach, and recognition through various awards."
                ),
                "digital_positioning": (
                    "Al Jazeera has a strong digital presence and audio strategy, effectively utilizing "
                    "diverse platforms to reach a global audience with in-depth reporting."
                ),
                "competitive_diff": (
                    "Al Jazeera differentiates itself through its unique editorial voice, extensive "
                    "coverage of underreported regions, and a strong commitment to social justice issues, "
                    "making it a distinctive player in global media."
                ),
            },
            "market_position": None,
            "trajectory": None,
        },
    },

    {
        "inputs": {
            "outlet_name": "BBC Arabic",
            "outlet_type": "COMPETITOR",
            "competitors": ["Al Jazeera", "France 24 Arabic"],
            "context_summary": (
                "BBC Arabic is the Arabic-language service of the BBC World Service, broadcasting "
                "since 1938 (radio) and 2008 (TV channel). Funded by the UK government via the BBC. "
                "Strong reputation for editorial independence and accuracy. "
                "Recent coverage data indicates limited output, raising operational concerns."
            ),
        },
        "outputs": {
            "scores": {
                "editorial_independence": {"score": 4.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "coverage_breadth":       {"score": 3.33, "alpha": 0.94, "agreement": "HIGH"},
                "audience_trust":         {"score": 4.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "investigative_capacity": {"score": 3.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "digital_positioning":    {"score": 2.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "competitive_diff":       {"score": 3.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "overall":                3.22,
            },
            "rationales": {
                "editorial_independence": (
                    "BBC Arabic demonstrates a strong level of editorial independence, particularly in its "
                    "commitment to diverse perspectives and its operational structure under the BBC World Service."
                ),
                "coverage_breadth": (
                    "BBC Arabic has a historically strong reputation for diverse coverage but currently shows "
                    "a concerning lack of recent content, impacting its perceived breadth and depth."
                ),
                "audience_trust": (
                    "BBC Arabic has a strong reputation for accuracy and transparency, but recent inactivity "
                    "raises concerns about its current operational status."
                ),
                "investigative_capacity": (
                    "BBC Arabic has a solid reputation for investigative journalism but recent inactivity "
                    "raises concerns about its current capacity."
                ),
                "digital_positioning": (
                    "BBC Arabic's recent lack of articles and historical coverage indicates significant "
                    "challenges in its digital presence and content strategy."
                ),
                "competitive_diff": (
                    "BBC Arabic has a solid reputation for diverse perspectives but faces challenges due to "
                    "recent inactivity and competition from other Arabic media outlets."
                ),
            },
            "market_position": None,
            "trajectory": None,
        },
    },

    {
        "inputs": {
            "outlet_name": "France 24 Arabic",
            "outlet_type": "COMPETITOR",
            "competitors": ["Al Jazeera", "BBC Arabic"],
            "context_summary": (
                "France 24 Arabic is the Arabic-language service of France 24, a French state-owned "
                "international news channel. Aligned with French foreign policy. "
                "Limited reach in Arabic-speaking markets compared to Al Jazeera and BBC Arabic. "
                "Struggles to differentiate in a competitive Arabic-language media landscape."
            ),
        },
        "outputs": {
            "scores": {
                "editorial_independence": {"score": 2.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "coverage_breadth":       {"score": 2.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "audience_trust":         {"score": 3.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "investigative_capacity": {"score": 2.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "digital_positioning":    {"score": 2.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "competitive_diff":       {"score": 2.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "overall":                2.17,
            },
            "rationales": {
                "editorial_independence": (
                    "France 24 Arabic's state ownership and alignment with French foreign policy "
                    "significantly compromise its editorial independence."
                ),
                "coverage_breadth": (
                    "France 24 Arabic's coverage appears limited in terms of recent output and depth, "
                    "suggesting challenges in maintaining a robust editorial presence."
                ),
                "audience_trust": (
                    "France 24 Arabic has a moderate level of trust due to its state funding and alignment "
                    "with French foreign policy, but recent lack of coverage raises concerns about its "
                    "operational effectiveness and public perception."
                ),
                "investigative_capacity": (
                    "France 24 Arabic shows limited investigative journalism capacity, lacking a dedicated "
                    "investigative team and recent major investigations."
                ),
                "digital_positioning": (
                    "France 24 Arabic has a limited digital and audio presence, struggling to maintain "
                    "relevance in a competitive media landscape."
                ),
                "competitive_diff": (
                    "France 24 Arabic struggles to differentiate itself in a competitive landscape dominated "
                    "by established Arabic-language news networks."
                ),
            },
            "market_position": None,
            "trajectory": None,
        },
    },

    # ──────────────────────────────────────────────────
    # REPORT 4: Financial Times (anchor) vs The Economist, Wall Street Journal
    # ──────────────────────────────────────────────────
    {
        "inputs": {
            "outlet_name": "Financial Times",
            "outlet_type": "TARGET",
            "competitors": ["The Economist", "Wall Street Journal"],
            "context_summary": (
                "The Financial Times is a London-based international daily newspaper owned by Nikkei Inc. "
                "since 2015. Known for financial, economic, and business journalism. "
                "Strong subscription model, professional readership, salmon-pink print edition. "
                "High audience trust particularly among financial professionals."
            ),
        },
        "outputs": {
            "scores": {
                "editorial_independence": {"score": 4.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "coverage_breadth":       {"score": 4.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "audience_trust":         {"score": 4.67, "alpha": 0.94, "agreement": "HIGH"},
                "investigative_capacity": {"score": 4.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "digital_positioning":    {"score": 4.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "competitive_diff":       {"score": 4.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "overall":                4.11,
            },
            "rationales": {
                "editorial_independence": (
                    "The Financial Times exhibits strong editorial independence, bolstered by its ownership "
                    "structure and commitment to journalistic integrity, though some concerns about commercial "
                    "interests remain."
                ),
                "coverage_breadth": (
                    "The Financial Times demonstrates a strong breadth and depth of coverage, particularly "
                    "in business and economic affairs, with notable investigative capacity and international focus."
                ),
                "audience_trust": (
                    "The Financial Times is widely regarded for its accuracy, transparency, and strong "
                    "correction policies, contributing to its high level of audience trust."
                ),
                "investigative_capacity": (
                    "The Financial Times has a strong investigative journalism capacity, particularly in "
                    "the realm of financial and corporate issues, supported by a dedicated team and "
                    "recognition in the industry."
                ),
                "digital_positioning": (
                    "The Financial Times demonstrates a strong digital presence and audio strategy, but "
                    "there is room for improvement in broader social media engagement."
                ),
                "competitive_diff": (
                    "The Financial Times distinguishes itself through its unique editorial voice and strong "
                    "brand identity focused on financial journalism, making it a leading source in its field."
                ),
            },
            "market_position": None,
            "trajectory": None,
        },
    },

    {
        "inputs": {
            "outlet_name": "The Economist",
            "outlet_type": "COMPETITOR",
            "competitors": ["Financial Times", "Wall Street Journal"],
            "context_summary": (
                "The Economist is a London-based weekly magazine founded in 1843. "
                "Known for data-driven analysis, global economics, and geopolitics coverage. "
                "Strong brand with a highly educated international readership. "
                "Moderate editorial independence due to ownership structure."
            ),
        },
        "outputs": {
            "scores": {
                "editorial_independence": {"score": 3.67, "alpha": 0.94, "agreement": "HIGH"},
                "coverage_breadth":       {"score": 4.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "audience_trust":         {"score": 4.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "investigative_capacity": {"score": 3.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "digital_positioning":    {"score": 4.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "competitive_diff":       {"score": 4.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "overall":                3.78,
            },
            "rationales": {
                "editorial_independence": (
                    "The Economist maintains a moderate level of editorial independence, influenced by "
                    "its ownership structure and commercial interests, while still striving for political neutrality."
                ),
                "coverage_breadth": (
                    "The Economist demonstrates a strong breadth and depth of coverage, particularly in "
                    "economics and geopolitics, though it occasionally relies on interpretive analysis "
                    "over original investigative reporting."
                ),
                "audience_trust": (
                    "The Economist has a strong track record for accuracy and transparency, bolstered by "
                    "a reputation for data-driven journalism and a commitment to correcting errors."
                ),
                "investigative_capacity": (
                    "The Economist exhibits a moderate level of investigative journalism capacity, focusing "
                    "primarily on data analysis and interpretive reporting rather than extensive original investigations."
                ),
                "digital_positioning": (
                    "The Economist has a strong digital and audio presence, leveraging high-quality content "
                    "and a robust social media strategy, though there is room for improvement in its app "
                    "and newsletter engagement."
                ),
                "competitive_diff": (
                    "The Economist distinguishes itself through its unique editorial voice, data-driven "
                    "analysis, and a strong brand presence in the global media landscape."
                ),
            },
            "market_position": None,
            "trajectory": None,
        },
    },

    {
        "inputs": {
            "outlet_name": "Wall Street Journal",
            "outlet_type": "COMPETITOR",
            "competitors": ["Financial Times", "The Economist"],
            "context_summary": (
                "The Wall Street Journal is a US daily newspaper owned by News Corp (Rupert Murdoch). "
                "Authoritative source for business and financial news. "
                "Significant investigative journalism resources. "
                "Editorial independence moderately affected by commercial ownership."
            ),
        },
        "outputs": {
            "scores": {
                "editorial_independence": {"score": 3.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "coverage_breadth":       {"score": 4.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "audience_trust":         {"score": 4.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "investigative_capacity": {"score": 4.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "digital_positioning":    {"score": 4.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "competitive_diff":       {"score": 4.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "overall":                3.83,
            },
            "rationales": {
                "editorial_independence": (
                    "The Wall Street Journal exhibits a moderate level of editorial independence, influenced "
                    "by its ownership structure and commercial interests while maintaining a reputation for "
                    "journalistic integrity."
                ),
                "coverage_breadth": (
                    "The Wall Street Journal demonstrates a strong breadth and depth of coverage, particularly "
                    "in business and international affairs, though it could expand its focus on more diverse "
                    "societal topics."
                ),
                "audience_trust": (
                    "The Wall Street Journal is generally regarded as a reliable source of news, particularly "
                    "in business and finance, although it faces criticism for potential biases in political reporting."
                ),
                "investigative_capacity": (
                    "The Wall Street Journal demonstrates strong investigative journalism capacity, particularly "
                    "in business and political reporting, bolstered by a dedicated team and significant resources."
                ),
                "digital_positioning": (
                    "The Wall Street Journal has a robust digital and audio presence, particularly in business "
                    "journalism, though it could enhance its podcast strategy further."
                ),
                "competitive_diff": (
                    "The Wall Street Journal distinguishes itself through its authoritative coverage of business "
                    "and finance, exclusive insights, and strong brand reputation."
                ),
            },
            "market_position": None,
            "trajectory": None,
        },
    },

    # ──────────────────────────────────────────────────
    # REPORT 5: Le Monde (anchor) vs Libération, Le Figaro
    # NOTE: Rationales failed to parse in the source report.
    # Scores are valid. Rationales set to None.
    # ──────────────────────────────────────────────────
    {
        "inputs": {
            "outlet_name": "Le Monde",
            "outlet_type": "TARGET",
            "competitors": ["Libération", "Le Figaro"],
            "context_summary": (
                "Le Monde is a French daily newspaper founded in 1944, considered France's newspaper of record. "
                "~2.44 million readers, ~500,000 subscribers (414K digital). "
                "Center-left editorial stance. Owned by Le Monde Group. "
                "No recent articles found in GDELT/Guardian data windows."
            ),
        },
        "outputs": {
            "scores": {
                "editorial_independence": {"score": 3.33, "alpha": 0.94, "agreement": "HIGH"},
                "coverage_breadth":       {"score": 4.0,  "alpha": 0.83, "agreement": "HIGH"},
                "audience_trust":         {"score": 3.33, "alpha": 0.94, "agreement": "HIGH"},
                "investigative_capacity": {"score": 3.33, "alpha": 0.94, "agreement": "HIGH"},
                "digital_positioning":    {"score": 3.33, "alpha": 0.94, "agreement": "HIGH"},
                "competitive_diff":       {"score": 3.33, "alpha": 0.94, "agreement": "HIGH"},
                "overall":                3.44,
            },
            "rationales": None,  # Parse failed in source report
            "market_position": None,
            "trajectory": None,
        },
    },

    {
        "inputs": {
            "outlet_name": "Libération",
            "outlet_type": "COMPETITOR",
            "competitors": ["Le Monde", "Le Figaro"],
            "context_summary": (
                "Libération is a French daily newspaper founded in 1973 by Jean-Paul Sartre. "
                "Left-wing editorial stance. Smaller circulation than Le Monde and Le Figaro. "
                "Known for cultural coverage and progressive politics."
            ),
        },
        "outputs": {
            "scores": {
                "editorial_independence": {"score": 3.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "coverage_breadth":       {"score": 3.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "audience_trust":         {"score": 3.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "investigative_capacity": {"score": 3.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "digital_positioning":    {"score": 3.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "competitive_diff":       {"score": 3.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "overall":                3.0,
            },
            "rationales": None,  # Parse failed in source report
            "market_position": None,
            "trajectory": None,
        },
    },

    {
        "inputs": {
            "outlet_name": "Le Figaro",
            "outlet_type": "COMPETITOR",
            "competitors": ["Le Monde", "Libération"],
            "context_summary": (
                "Le Figaro is one of France's oldest and most widely read daily newspapers, founded in 1826. "
                "Conservative/center-right editorial stance. Owned by Dassault Group. "
                "Strong digital presence and broad national readership."
            ),
        },
        "outputs": {
            "scores": {
                "editorial_independence": {"score": 3.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "coverage_breadth":       {"score": 3.33, "alpha": 0.94, "agreement": "HIGH"},
                "audience_trust":         {"score": 3.33, "alpha": 0.94, "agreement": "HIGH"},
                "investigative_capacity": {"score": 3.33, "alpha": 0.94, "agreement": "HIGH"},
                "digital_positioning":    {"score": 3.33, "alpha": 0.94, "agreement": "HIGH"},
                "competitive_diff":       {"score": 3.33, "alpha": 0.94, "agreement": "HIGH"},
                "overall":                3.22,
            },
            "rationales": None,  # Parse failed in source report
            "market_position": None,
            "trajectory": None,
        },
    },

    # ──────────────────────────────────────────────────
    # REPORT 6: Der Spiegel (anchor) vs Die Zeit, Süddeutsche Zeitung
    # Note: same outlets as Report 1 but from Der Spiegel's perspective as anchor
    # ──────────────────────────────────────────────────
    {
        "inputs": {
            "outlet_name": "Der Spiegel",
            "outlet_type": "TARGET",
            "competitors": ["Die Zeit", "Süddeutsche Zeitung"],
            "context_summary": (
                "Der Spiegel is a weekly news magazine founded in 1947, based in Hamburg. "
                "One of Europe's largest news magazines (~724,000 weekly copies). "
                "Founder Rudolf Augstein was a World Press Freedom Hero. "
                "Strong tradition of investigative journalism including Panama Papers. "
                "Article volume: 8 (last 30d), 15 (90d), 20 (180d). Emerging topics: "
                "US democracy, climate change, Russia-China cooperation, migration."
            ),
        },
        "outputs": {
            "scores": {
                "editorial_independence": {"score": 4.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "coverage_breadth":       {"score": 4.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "audience_trust":         {"score": 4.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "investigative_capacity": {"score": 4.33, "alpha": 0.94, "agreement": "HIGH"},
                "digital_positioning":    {"score": 4.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "competitive_diff":       {"score": 4.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "overall":                4.06,
            },
            "rationales": {
                "editorial_independence": (
                    "Der Spiegel maintains a strong reputation for editorial independence, bolstered by "
                    "its commitment to investigative journalism and a clear separation from commercial interests."
                ),
                "coverage_breadth": (
                    "Der Spiegel is known for its broad and deep coverage of a wide range of topics, "
                    "particularly in investigative journalism and international affairs."
                ),
                "audience_trust": (
                    "Der Spiegel has a strong reputation for accuracy and investigative journalism, though "
                    "it faces challenges in maintaining public trust in a rapidly changing media landscape."
                ),
                "investigative_capacity": (
                    "Der Spiegel has a strong reputation for investigative journalism, supported by a "
                    "dedicated team and significant impact on public discourse, although it faces challenges "
                    "in current digital media dynamics."
                ),
                "digital_positioning": (
                    "Der Spiegel has a strong digital presence with high-quality investigative journalism, "
                    "a solid podcast offering, and effective use of social media, though it could enhance "
                    "its app and newsletter strategy."
                ),
                "competitive_diff": (
                    "Der Spiegel distinguishes itself through its strong investigative journalism and "
                    "critical editorial voice, making it a significant player in the German media landscape."
                ),
            },
            "market_position": None,
            "trajectory": None,
        },
    },

    # ──────────────────────────────────────────────────
    # REPORT 7: Reuters (anchor) vs Associated Press, Bloomberg
    # ──────────────────────────────────────────────────
    {
        "inputs": {
            "outlet_name": "Reuters",
            "outlet_type": "TARGET",
            "competitors": ["Associated Press", "Bloomberg"],
            "context_summary": (
                "Reuters is an international news agency founded in 1851, owned by Thomson Reuters. "
                "Known for impartiality, accuracy, and speed in breaking news. "
                "Significant global reach with correspondents worldwide. "
                "Strong reputation in financial and political reporting."
            ),
        },
        "outputs": {
            "scores": {
                "editorial_independence": {"score": 4.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "coverage_breadth":       {"score": 4.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "audience_trust":         {"score": 4.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "investigative_capacity": {"score": 4.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "digital_positioning":    {"score": 4.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "competitive_diff":       {"score": 4.0, "alpha": 1.00, "agreement": "CONSENSUS"},
                "overall":                4.0,
            },
            "rationales": {
                "editorial_independence": (
                    "Reuters maintains a strong commitment to impartiality and accuracy, though its "
                    "ownership by Thomson Reuters raises some concerns about potential commercial influence."
                ),
                "coverage_breadth": (
                    "Reuters demonstrates a broad and deep coverage capacity, particularly in international "
                    "news and financial reporting, although recent data availability raises some concerns."
                ),
                "audience_trust": (
                    "Reuters maintains a strong reputation for accuracy and impartiality, though recent "
                    "coverage data raises questions about its current operations."
                ),
                "investigative_capacity": (
                    "Reuters has a strong investigative journalism capacity, supported by a dedicated team "
                    "and a history of significant investigations, although recent coverage data suggests a "
                    "potential gap in output."
                ),
                "digital_positioning": (
                    "Reuters has a strong digital and audio presence, characterized by high-quality reporting "
                    "and a substantial global reach, though recent content availability issues are a concern."
                ),
                "competitive_diff": (
                    "Reuters maintains a strong reputation for impartiality and accuracy, distinguishing "
                    "itself as a reliable source for global news, particularly in financial reporting."
                ),
            },
            "market_position": None,
            "trajectory": None,
        },
    },

    {
        "inputs": {
            "outlet_name": "Associated Press",
            "outlet_type": "COMPETITOR",
            "competitors": ["Reuters", "Bloomberg"],
            "context_summary": (
                "The Associated Press (AP) is a US-based not-for-profit news cooperative founded in 1846. "
                "Widely regarded as one of the most trusted news sources globally. "
                "Provides content to thousands of media outlets worldwide. "
                "Strong commitment to factual, unbiased reporting."
            ),
        },
        "outputs": {
            "scores": {
                "editorial_independence": {"score": 4.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "coverage_breadth":       {"score": 4.67, "alpha": 0.94, "agreement": "HIGH"},
                "audience_trust":         {"score": 5.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "investigative_capacity": {"score": 4.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "digital_positioning":    {"score": 4.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "competitive_diff":       {"score": 4.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "overall":                4.28,
            },
            "rationales": {
                "editorial_independence": (
                    "The Associated Press operates as a not-for-profit cooperative, which supports its "
                    "editorial independence and commitment to unbiased reporting."
                ),
                "coverage_breadth": (
                    "The Associated Press provides broad and deep coverage across a wide range of topics, "
                    "demonstrating strong investigative capacity and international reach."
                ),
                "audience_trust": (
                    "The Associated Press is widely regarded as a highly trustworthy news source due to "
                    "its long-standing commitment to accuracy, transparency, and journalistic integrity."
                ),
                "investigative_capacity": (
                    "The Associated Press demonstrates strong investigative journalism capacity with a "
                    "dedicated team, a history of significant investigations, and numerous awards."
                ),
                "digital_positioning": (
                    "The Associated Press has a strong digital and audio presence, leveraging its extensive "
                    "network and reputation for reliable reporting to engage users across multiple platforms."
                ),
                "competitive_diff": (
                    "The Associated Press distinguishes itself through its cooperative model, commitment to "
                    "factual reporting, and its significant influence on journalistic standards."
                ),
            },
            "market_position": None,
            "trajectory": None,
        },
    },

    {
        "inputs": {
            "outlet_name": "Bloomberg",
            "outlet_type": "COMPETITOR",
            "competitors": ["Reuters", "Associated Press"],
            "context_summary": (
                "Bloomberg is a global financial data and media company founded by Michael Bloomberg in 1981. "
                "Primarily focused on financial and economic news. "
                "Strong data services and professional terminal product (Bloomberg Terminal). "
                "Editorial independence moderately constrained by ownership structure."
            ),
        },
        "outputs": {
            "scores": {
                "editorial_independence": {"score": 3.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "coverage_breadth":       {"score": 4.33, "alpha": 0.94, "agreement": "HIGH"},
                "audience_trust":         {"score": 4.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "investigative_capacity": {"score": 3.67, "alpha": 0.94, "agreement": "HIGH"},
                "digital_positioning":    {"score": 4.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "competitive_diff":       {"score": 4.0,  "alpha": 1.00, "agreement": "CONSENSUS"},
                "overall":                3.83,
            },
            "rationales": {
                "editorial_independence": (
                    "Bloomberg exhibits a moderate level of editorial independence, influenced by its "
                    "ownership structure and focus on financial interests."
                ),
                "coverage_breadth": (
                    "Bloomberg offers extensive coverage of financial and economic topics with strong "
                    "investigative capacity and international reach, though it may lack depth in social "
                    "and environmental issues compared to broader news outlets."
                ),
                "audience_trust": (
                    "Bloomberg maintains a strong reputation for accuracy and in-depth financial reporting, "
                    "though it faces challenges related to its ownership structure and potential biases."
                ),
                "investigative_capacity": (
                    "Bloomberg has a moderate capacity for investigative journalism, primarily focused on "
                    "financial and corporate issues, but lacks a dedicated investigative team that consistently "
                    "produces major investigations."
                ),
                "digital_positioning": (
                    "Bloomberg demonstrates a strong digital and audio strategy, particularly in financial "
                    "news coverage, podcasting, and social media engagement."
                ),
                "competitive_diff": (
                    "Bloomberg distinguishes itself through its strong focus on financial and economic news, "
                    "exclusive data services, and a reputation for in-depth analysis tailored to professionals."
                ),
            },
            "market_position": None,
            "trajectory": None,
        },
    },
]


# ──────────────────────────────────────────────────────────────────────────────
# DATASET SUMMARY
# ──────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print(f"Total examples: {len(EXAMPLES)}")
    print()
    targets = [e for e in EXAMPLES if e["inputs"]["outlet_type"] == "TARGET"]
    competitors = [e for e in EXAMPLES if e["inputs"]["outlet_type"] == "COMPETITOR"]
    print(f"Target outlets (anchor): {len(targets)}")
    print(f"Competitor outlets:      {len(competitors)}")
    print()
    print("Outlets in dataset:")
    for e in EXAMPLES:
        name = e["inputs"]["outlet_name"]
        otype = e["inputs"]["outlet_type"]
        overall = e["outputs"]["scores"]["overall"]
        has_rationale = "✓ rationales" if e["outputs"]["rationales"] else "✗ no rationales (parse failed)"
        print(f"  {name:<30} [{otype:<10}] overall={overall:.2f}  {has_rationale}")

    print()
    print("Score range across all examples:")
    all_overalls = [e["outputs"]["scores"]["overall"] for e in EXAMPLES]
    print(f"  Min: {min(all_overalls):.2f}  Max: {max(all_overalls):.2f}  "
          f"Avg: {sum(all_overalls)/len(all_overalls):.2f}")
