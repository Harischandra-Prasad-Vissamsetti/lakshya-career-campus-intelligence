"""Shared canonical vocabulary for interests and favourite subjects.

Every career in the knowledge base must reference ONLY names from these lists (and skills from the
skill library). Keys are canonical English names (lower case). Aliases help typed-input matching.
"""

INTEREST_GROUPS = {
    "Technology": [
        "coding", "apps", "websites", "games", "artificial intelligence", "data", "cybersecurity", "cloud computing",
        "networks", "electronics", "robotics", "internet of things", "gadgets", "hardware", "automation", "space",
    ],
    "Creative": [
        "design", "art", "drawing", "photography", "videography", "music", "writing", "storytelling", "fashion",
        "animation", "film", "acting", "dance", "interiors", "crafts", "social media",
    ],
    "Science & Research": [
        "research", "experiments", "biology", "chemistry", "physics", "environment", "nature", "astronomy",
        "mathematics", "puzzles", "patterns", "laboratory work", "agriculture", "animals", "medicine", "genetics",
    ],
    "Business & Money": [
        "business", "entrepreneurship", "finance", "investing", "banking", "accounting", "marketing", "sales",
        "economics", "trading", "e-commerce", "management", "strategy", "numbers",
    ],
    "People & Society": [
        "teaching", "helping people", "healthcare", "counselling", "psychology", "law", "justice", "politics",
        "public service", "social work", "community", "languages", "history", "travel", "culture", "journalism",
        "children", "elderly care",
    ],
    "Hands-on & Active": [
        "building", "machines", "vehicles", "construction", "cooking", "hospitality", "beauty", "repair work",
        "aviation", "sports", "fitness", "defence", "adventure", "outdoors", "driving", "events",
    ],
}
INTERESTS = [i for g in INTEREST_GROUPS.values() for i in g]

INTEREST_ALIASES = {
    "programming": "coding", "software": "coding", "app development": "apps", "mobile apps": "apps", "web": "websites",
    "web development": "websites", "gaming": "games", "game development": "games", "ai": "artificial intelligence",
    "machine learning": "artificial intelligence", "analytics": "data", "hacking": "cybersecurity", "security": "cybersecurity",
    "cloud": "cloud computing", "networking": "networks", "iot": "internet of things", "drones": "robotics",
    "technology": "gadgets", "computers": "hardware", "graphic design": "design", "ui design": "design",
    "painting": "art", "sketching": "drawing", "video editing": "videography", "singing": "music", "reading": "writing",
    "blogging": "writing", "stories": "storytelling", "cinema": "film", "movies": "film", "theatre": "acting",
    "interior design": "interiors", "handicrafts": "crafts", "content creation": "social media", "youtube": "social media",
    "science": "research", "lab": "laboratory work", "lab experiments": "experiments", "ecology": "environment",
    "climate": "environment", "wildlife": "nature", "stars": "astronomy", "maths": "mathematics", "logic": "puzzles",
    "farming": "agriculture", "pets": "animals", "doctor": "medicine", "health": "healthcare", "dna": "genetics",
    "startups": "entrepreneurship", "stock market": "investing", "shares": "investing", "money": "finance",
    "bank": "banking", "accounts": "accounting", "advertising": "marketing", "selling": "sales", "online business": "e-commerce",
    "leadership": "management", "planning": "strategy", "analysis": "numbers", "teaching children": "children",
    "education": "teaching", "mentoring": "helping people", "volunteering": "social work", "mental health": "counselling",
    "court": "law", "legal": "law", "civil services": "public service", "government": "public service", "ias": "public service",
    "language learning": "languages", "linguistics": "languages", "tourism": "travel", "media": "journalism", "news": "journalism",
    "kids": "children", "old age": "elderly care", "construction work": "construction", "mechanical": "machines",
    "cars": "vehicles", "bikes": "vehicles", "food": "cooking", "chef": "cooking", "hotel": "hospitality", "makeup": "beauty",
    "salon": "beauty", "repair": "repair work", "flying": "aviation", "aircraft": "aviation", "games and sports": "sports",
    "gym": "fitness", "army": "defence", "military": "defence", "police": "defence", "trekking": "adventure",
    "nature walks": "outdoors", "wedding planning": "events", "event management": "events",
}

SUBJECT_GROUPS = {
    "Sciences": ["mathematics", "physics", "chemistry", "biology", "computer science", "statistics", "environmental science",
                 "electronics", "information technology", "biotechnology", "geology", "astronomy"],
    "Commerce & Management": ["accountancy", "business studies", "economics", "commerce", "banking and finance", "entrepreneurship"],
    "Humanities & Languages": ["english", "telugu", "hindi", "sanskrit", "history", "geography", "political science",
                               "sociology", "psychology", "philosophy", "literature", "social studies", "public administration",
                               "journalism and mass communication"],
    "Engineering & Technical": ["engineering drawing", "mechanics", "electrical engineering", "civil engineering",
                                "mechanical engineering", "workshop practice", "vocational studies"],
    "Arts & Others": ["fine arts", "music", "dance", "physical education", "home science", "agriculture", "law studies",
                      "health science", "general knowledge"],
}
SUBJECTS = [s for g in SUBJECT_GROUPS.values() for s in g]

SUBJECT_ALIASES = {
    "maths": "mathematics", "math": "mathematics", "cs": "computer science", "computers": "computer science",
    "it": "information technology", "bio": "biology", "botany": "biology", "zoology": "biology", "life sciences": "biology",
    "chem": "chemistry", "maths and statistics": "statistics", "evs": "environmental science", "science": "physics",
    "accounts": "accountancy", "accounting": "accountancy", "bst": "business studies", "management": "business studies",
    "eco": "economics", "civics": "political science", "polity": "political science", "social": "social studies",
    "social science": "social studies", "eng": "english", "english literature": "literature", "drawing": "fine arts",
    "art": "fine arts", "arts": "fine arts", "pe": "physical education", "sports": "physical education",
    "ece": "electronics", "eee": "electrical engineering", "civil": "civil engineering", "mech": "mechanical engineering",
    "law": "law studies", "legal studies": "law studies", "gk": "general knowledge", "current affairs": "general knowledge",
    "mass communication": "journalism and mass communication", "nursing": "health science", "pharmacy": "health science",
    "medical": "health science", "hindi literature": "hindi", "telugu literature": "telugu", "mathematics and physics": "mathematics",
}

# Soft / transferable skills that exist in the skill library (both data files may reference them).
COMMON_SKILLS = [
    "communication", "leadership", "teamwork", "problem solving", "critical thinking", "time management",
    "public speaking", "english", "creativity", "adaptability", "negotiation", "presentation", "research",
    "customer service", "project management", "decision making", "emotional intelligence", "storytelling",
]
