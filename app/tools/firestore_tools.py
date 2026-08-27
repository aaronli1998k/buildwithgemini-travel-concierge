"""Firestore tools for Travel Concierge agent.

Project ID is hardcoded to "qwiklabs-gcp-03-cf6850c4a932" as required for
compatibility with Agent Platform deployment.
"""

from google.cloud import firestore
from google.cloud.firestore_v1.base_query import FieldFilter

PROJECT_ID = "qwiklabs-gcp-03-cf6850c4a932"
COLLECTION_NAME = "hotels"


def _get_firestore_client():
    return firestore.Client(project=PROJECT_ID)


def search_hotels(city: str = "", category_4_only: bool = False) -> str:
    """Searches the Firestore database for hotels matching search criteria.

    Args:
        city: Optional city name to filter hotels by (e.g. "Tokyo", "Bali", "Amsterdam").
        category_4_only: If True, only returns hotels eligible for Hyatt Category 4 award redemption.

    Returns:
        String list of matching hotel details or a message if no hotels found.
    """
    db = _get_firestore_client()
    query = db.collection(COLLECTION_NAME)

    if category_4_only:
        query = query.where(filter=FieldFilter("is_category_4_eligible", "==", True))


    docs = query.stream()
    matching_hotels = []

    for doc in docs:
        data = doc.to_dict()
        if city:
            doc_city = str(data.get("city", "")).lower()
            if city.lower() not in doc_city:
                continue

        amenities_str = ", ".join(data.get("amenities", []))
        matching_hotels.append(
            f"• [{data.get('id')}] {data.get('name')} - {data.get('city')}, {data.get('country')}\n"
            f"  Category: {data.get('category')} | Cash Rate: ${data.get('cash_rate_night')}/night | "
            f"Points Rate: {data.get('points_rate_night')} points/night\n"
            f"  Category 4 Certificate Eligible: {'Yes' if data.get('is_category_4_eligible') else 'No'}\n"
            f"  Description: {data.get('description')}\n"
            f"  Amenities: {amenities_str}"
        )

    if not matching_hotels:
        return f"No hotels found in Firestore database matching city='{city}', category_4_only={category_4_only}."

    return "Found the following hotels in database:\n\n" + "\n\n".join(matching_hotels)


def get_hotel_details(hotel_id: str) -> str:
    """Gets detailed information for a specific hotel from Firestore by its ID.

    Args:
        hotel_id: The unique document ID of the hotel (e.g., "hyatt-regency-tokyo-bay").

    Returns:
        Formatted string containing the hotel details.
    """
    db = _get_firestore_client()
    doc_ref = db.collection(COLLECTION_NAME).document(hotel_id)
    doc = doc_ref.get()

    if not doc.exists:
        return f"Hotel with ID '{hotel_id}' not found in Firestore database."

    data = doc.to_dict()
    amenities_str = ", ".join(data.get("amenities", []))
    return (
        f"Hotel Details for ID '{hotel_id}':\n"
        f"Name: {data.get('name')}\n"
        f"Location: {data.get('city')}, {data.get('country')}\n"
        f"Hyatt Category: {data.get('category')}\n"
        f"Cash Rate: ${data.get('cash_rate_night')}/night\n"
        f"Points Rate: {data.get('points_rate_night')} points/night\n"
        f"Category 4 Certificate Eligible: {'Yes' if data.get('is_category_4_eligible') else 'No'}\n"
        f"Description: {data.get('description')}\n"
        f"Amenities: {amenities_str}"
    )


def add_hotel_recommendation(
    hotel_id: str,
    name: str,
    city: str,
    country: str,
    category: int,
    cash_rate_night: float,
    points_rate_night: int,
    is_category_4_eligible: bool,
    description: str,
    amenities: list[str],
) -> str:
    """Adds or updates a hotel recommendation record in the Firestore database.

    Args:
        hotel_id: Unique identifier for the hotel (slug format, e.g. "grand-hyatt-tokyo").
        name: Full hotel name.
        city: City where hotel is located.
        country: Country where hotel is located.
        category: Hyatt award category number (1-8).
        cash_rate_night: Estimated average cash rate per night in USD.
        points_rate_night: Estimated points required per night.
        is_category_4_eligible: True if eligible for Hyatt Category 1-4 free night certificate.
        description: Overview of property features and value proposition.
        amenities: List of key hotel amenities.

    Returns:
        Status message confirming the record creation.
    """
    db = _get_firestore_client()
    data = {
        "id": hotel_id,
        "name": name,
        "city": city,
        "country": country,
        "category": category,
        "cash_rate_night": cash_rate_night,
        "points_rate_night": points_rate_night,
        "is_category_4_eligible": is_category_4_eligible,
        "description": description,
        "amenities": amenities,
    }
    db.collection(COLLECTION_NAME).document(hotel_id).set(data)
    return f"Successfully saved hotel '{name}' ({hotel_id}) to Firestore database."
