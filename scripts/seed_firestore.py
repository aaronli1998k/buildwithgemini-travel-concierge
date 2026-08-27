"""Seed script to populate Firestore database with Hyatt Category 4 hotel recommendations.

Project ID is hardcoded as required for Agent Platform compatibility.
"""

from google.cloud import firestore

PROJECT_ID = "qwiklabs-gcp-03-cf6850c4a932"

COLLECTION_NAME = "hotels"

SEED_HOTELS = [
    {
        "id": "hyatt-regency-tokyo-bay",
        "name": "Hyatt Regency Tokyo Bay",
        "city": "Tokyo",
        "country": "Japan",
        "category": 4,
        "cash_rate_night": 280.0,
        "points_rate_night": 15000,
        "is_category_4_eligible": True,
        "description": "Bayfront hotel near Tokyo Disney Resort and central Tokyo, excellent Category 4 award redemption.",
        "amenities": ["Free Shuttle", "Ocean View", "Lounge", "Fitness Center"],
    },
    {
        "id": "andaz-bali-sanur",
        "name": "Andaz Bali",
        "city": "Bali",
        "country": "Indonesia",
        "category": 4,
        "cash_rate_night": 350.0,
        "points_rate_night": 15000,
        "is_category_4_eligible": True,
        "description": "Beachfront resort in Sanur with traditional Balinese village architecture and lush gardens.",
        "amenities": ["Beachfront", "Spa", "Multiple Pools", "Free Breakfast"],
    },
    {
        "id": "hyatt-regency-amsterdam",
        "name": "Hyatt Regency Amsterdam",
        "city": "Amsterdam",
        "country": "Netherlands",
        "category": 4,
        "cash_rate_night": 320.0,
        "points_rate_night": 15000,
        "is_category_4_eligible": True,
        "description": "Botanical-inspired city hotel located in the cultural Plantage district.",
        "amenities": ["Fitness Center", "Botanical Bar", "Bike Rental", "Pet Friendly"],
    },
    {
        "id": "grand-hyatt-melbourne",
        "name": "Grand Hyatt Melbourne",
        "city": "Melbourne",
        "country": "Australia",
        "category": 4,
        "cash_rate_night": 260.0,
        "points_rate_night": 15000,
        "is_category_4_eligible": True,
        "description": "Iconic luxury hotel in downtown Melbourne on Collins Street.",
        "amenities": ["City View", "Tennis Court", "Indoor Pool", "Executive Lounge"],
    },
    {
        "id": "park-hyatt-saigon",
        "name": "Park Hyatt Saigon",
        "city": "Ho Chi Minh City",
        "country": "Vietnam",
        "category": 4,
        "cash_rate_night": 310.0,
        "points_rate_night": 15000,
        "is_category_4_eligible": True,
        "description": "French colonial-style luxury hotel overlooking Lam Son Square.",
        "amenities": ["Outdoor Pool", "Luxury Spa", "Fine Dining", "Central Location"],
    },
]


def seed_database():
    print(f"Connecting to Firestore for project: '{PROJECT_ID}'...")
    db = firestore.Client(project=PROJECT_ID)
    collection_ref = db.collection(COLLECTION_NAME)

    for item in SEED_HOTELS:
        doc_id = item["id"]
        doc_ref = collection_ref.document(doc_id)
        doc_ref.set(item)
        print(f"  - Seeded hotel: {item['name']} ({doc_id})")

    print("✅ Firestore database seeding completed successfully.")


if __name__ == "__main__":
    seed_database()
