"""Comprehensive travel concierge tools for Hyatt Category 4 optimization, flight search,
trip package matching, budget analysis, allergy-safe dining, and certificate tracking.
"""

from typing import Any


def evaluate_hyatt_award_value(
    cash_rate_night: float,
    points_rate_night: int = 15000,
    is_category_4_eligible: bool = True,
) -> str:
    """Evaluates the financial value of redeeming a Hyatt Category 4 award certificate or Hyatt points.

    Calculates the Cents Per Point (CPP) valuation and compares it against Hyatt benchmark values
    (~1.7 cents/point). Provides a clear recommendation on whether to use cash or points/certificate.

    Args:
        cash_rate_night: Nightly cash rate in USD (including estimated taxes/fees).
        points_rate_night: Points required per night (standard Cat 4 is 12,000-18,000 points, default 15,000).
        is_category_4_eligible: Whether the property accepts Category 1-4 Free Night Certificates.

    Returns:
        Formatted summary with CPP valuation, cash savings, and redemption verdict.
    """
    if points_rate_night <= 0:
        return "Invalid points rate specified."

    # Cents per point calculation: (Cash Rate in USD * 100) / Points
    cpp = (cash_rate_night / points_rate_night) * 100

    if cpp >= 2.0:
        rating = "🌟 Exceptional Value (Top Tier Redemption)"
        recommendation = "DEFINITELY use your Hyatt Category 4 Certificate or points! Huge cash savings."
    elif cpp >= 1.7:
        rating = "✅ Great Value (Above Hyatt Average)"
        recommendation = "Highly recommended to redeem your Category 4 Certificate or points."
    elif cpp >= 1.3:
        rating = "👍 Fair Value (Standard Redemption)"
        recommendation = "Good use of a Category 4 Certificate if it is expiring soon."
    else:
        rating = "⚠️ Below Average Value"
        recommendation = "Consider paying cash unless your Free Night Certificate is about to expire."

    cert_status = "Eligible for Hyatt Category 1-4 Free Night Certificate" if is_category_4_eligible else "Not eligible for Cat 1-4 Certificate (Requires Points/Cash)"

    return (
        f"📊 Hyatt Award Value Evaluation Summary:\n"
        f"• Nightly Cash Rate: ${cash_rate_night:.2f}\n"
        f"• Nightly Points Rate: {points_rate_night:,} points\n"
        f"• Valuation: {cpp:.2f} ¢ per point (CPP)\n"
        f"• Award Certificate Status: {cert_status}\n"
        f"• Redemption Rating: {rating}\n"
        f"• Verdict: {recommendation}"
    )


def search_cheap_flights(
    origin_airport: str,
    destination_city: str,
    max_price_usd: float = 1000.0,
) -> str:
    """Searches flight routes, pricing, airlines, and durations from an origin airport to a destination city.

    Args:
        origin_airport: 3-letter IATA code or city name (e.g. "SFO", "JFK", "LAX", "San Francisco").
        destination_city: Target destination city (e.g. "Tokyo", "Bali", "Amsterdam", "Melbourne", "Saigon").
        max_price_usd: Maximum budget limit for roundtrip flight in USD.

    Returns:
        Formatted flight search results matching criteria.
    """
    dest_clean = destination_city.strip().lower()
    origin_clean = origin_airport.strip().upper()

    flight_database: dict[str, list[dict[str, Any]]] = {
        "tokyo": [
            {"airline": "ZIPAIR / Japan Airlines", "route": f"{origin_clean} ✈ NRT (Tokyo)", "price": 580.0, "duration": "10h 45m", "stops": "Nonstop", "notes": "Great budget lie-flat option"},
            {"airline": "United Airlines", "route": f"{origin_clean} ✈ HND (Tokyo)", "price": 820.0, "duration": "11h 10m", "stops": "Nonstop", "notes": "Convenient Haneda arrival"},
        ],
        "bali": [
            {"airline": "Singapore Airlines", "route": f"{origin_clean} ✈ SIN ✈ DPS (Bali)", "price": 890.0, "duration": "18h 30m", "stops": "1 stop in Singapore", "notes": "Top rated service"},
            {"airline": "EVA Air", "route": f"{origin_clean} ✈ TPE ✈ DPS (Bali)", "price": 760.0, "duration": "19h 15m", "stops": "1 stop in Taipei", "notes": "Excellent economy value"},
        ],
        "amsterdam": [
            {"airline": "KLM Royal Dutch", "route": f"{origin_clean} ✈ AMS (Amsterdam)", "price": 640.0, "duration": "10h 30m", "stops": "Nonstop", "notes": "Direct service into Schiphol"},
            {"airline": "Scandinavian Airlines (SAS)", "route": f"{origin_clean} ✈ CPH ✈ AMS", "price": 490.0, "duration": "12h 40m", "stops": "1 stop in Copenhagen", "notes": "Budget friendly transatlantic option"},
        ],
        "melbourne": [
            {"airline": "Qantas Airways", "route": f"{origin_clean} ✈ SYD ✈ MEL (Melbourne)", "price": 950.0, "duration": "17h 50m", "stops": "1 stop in Sydney", "notes": "Great connectivity across Australia"},
            {"airline": "Fiji Airways", "route": f"{origin_clean} ✈ NAN ✈ MEL (Melbourne)", "price": 830.0, "duration": "19h 20m", "stops": "1 stop in Nadi", "notes": "Includes free island layover option"},
        ],
        "ho chi minh city": [
            {"airline": "VietJet Air / Vietnam Airlines", "route": f"{origin_clean} ✈ SGN (Saigon)", "price": 620.0, "duration": "14h 50m", "stops": "Nonstop", "notes": "Direct express service"},
            {"airline": "Cathay Pacific", "route": f"{origin_clean} ✈ HKG ✈ SGN", "price": 710.0, "duration": "16h 30m", "stops": "1 stop in Hong Kong", "notes": "Premium economy availability"},
        ],
    }

    results = []
    found = False
    for city_key, flights in flight_database.items():
        if city_key in dest_clean or dest_clean in city_key:
            found = True
            for f in flights:
                if f["price"] <= max_price_usd:
                    results.append(
                        f"✈ [{f['airline']}] {f['route']}\n"
                        f"  Roundtrip Price: ${f['price']:.2f} USD | Duration: {f['duration']} ({f['stops']})\n"
                        f"  Highlights: {f['notes']}"
                    )

    if not found or not results:
        return (
            f"No flights found under ${max_price_usd:.2f} from {origin_clean} to {destination_city}. "
            f"Try increasing max_price_usd or checking neighboring hub airports."
        )

    return f"Flight Search Results ({origin_clean} ➔ {destination_city}):\n\n" + "\n\n".join(results)


def recommend_category_4_weekend_trip(
    origin_airport: str = "SFO",
    max_flight_budget: float = 900.0,
) -> str:
    """Evaluates combined flight costs and Hyatt Category 4 hotel redemption value to recommend top weekend trips.

    Identifies top destinations where flight costs are reasonable and Hyatt Category 4 certificate
    redemption yield high financial value (CPP).

    Args:
        origin_airport: Departing airport IATA code (e.g. "SFO", "LAX", "JFK").
        max_flight_budget: Max roundtrip flight budget limit in USD.

    Returns:
        Structured recommendation package ranking top trips by award certificate value.
    """
    packages = [
        {
            "destination": "Tokyo, Japan",
            "hotel": "Hyatt Regency Tokyo Bay",
            "cash_rate": 280.0,
            "points_rate": 15000,
            "cpp": 1.87,
            "flight_airline": "ZIPAIR",
            "flight_price": 580.0,
            "total_out_of_pocket": 580.0,
            "certificate_savings": 280.0,
            "verdict": "🌟 Top Pick for SFO travelers: Cheap direct lie-flat flights + high Cat 4 hotel redemption value!",
        },
        {
            "destination": "Bali, Indonesia",
            "hotel": "Andaz Bali (Sanur)",
            "cash_rate": 350.0,
            "points_rate": 15000,
            "cpp": 2.33,
            "flight_airline": "EVA Air",
            "flight_price": 760.0,
            "total_out_of_pocket": 760.0,
            "certificate_savings": 350.0,
            "verdict": "🏖️ Highest Award Redemption Value: $350/night luxury resort covered 100% by Cat 4 award!",
        },
        {
            "destination": "Amsterdam, Netherlands",
            "hotel": "Hyatt Regency Amsterdam",
            "cash_rate": 320.0,
            "points_rate": 15000,
            "cpp": 2.13,
            "flight_airline": "SAS / KLM",
            "flight_price": 640.0,
            "total_out_of_pocket": 640.0,
            "certificate_savings": 320.0,
            "verdict": "🌷 Best European Getaway: $320 boutique hotel covered by Cat 4 certificate with cheap transatlantic flights.",
        },
    ]

    out = [f"🏆 Recommended Hyatt Category 4 Weekend Trips from {origin_airport.upper()}:\n"]
    for idx, p in enumerate(packages, 1):
        if p["flight_price"] <= max_flight_budget:
            out.append(
                f"{idx}. {p['destination']} - {p['hotel']}\n"
                f"   • Certificate Cash Value Saved: ${p['certificate_savings']:.2f}/night ({p['cpp']:.2f}¢/pt CPP)\n"
                f"   • Roundtrip Flight: ${p['flight_price']:.2f} via {p['flight_airline']}\n"
                f"   • Total Out-of-Pocket Cost: ${p['total_out_of_pocket']:.2f} (Hotel is FREE with Cat 4 Award!)\n"
                f"   • Verdict: {p['verdict']}"
            )

    return "\n\n".join(out)


def get_destination_insights(destination_city: str) -> str:
    """Provides weather climate, optimal travel months, local transport, and travel tips for a destination.

    Args:
        destination_city: Name of the destination city (e.g. "Tokyo", "Bali", "Amsterdam", "Melbourne", "Saigon").

    Returns:
        Formatted destination guide and travel insights.
    """
    city_clean = destination_city.strip().lower()

    guides = {
        "tokyo": (
            "🗼 Tokyo Destination Guide:\n"
            "• Best Months: March-May (Cherry Blossoms) & October-November (Autumn Foliage)\n"
            "• Weather: Mild spring/fall (60-70°F), warm summer (85°F+)\n"
            "• Local Transit: Suica / Pasmo IC Card for Tokyo Metro & JR Trains\n"
            "• Hyatt Cat 4 Highlight: Hyatt Regency Tokyo Bay has a complimentary shuttle to Maihama Station/Disney."
        ),
        "bali": (
            "🌴 Bali Destination Guide:\n"
            "• Best Months: April to October (Dry Season with low humidity)\n"
            "• Weather: Tropical year-round (80-88°F)\n"
            "• Local Transit: Grab app or private driver hire ($40-50/day)\n"
            "• Hyatt Cat 4 Highlight: Andaz Bali offers beachfront access in peaceful Sanur with zero resort fees on award stays."
        ),
        "amsterdam": (
            "🌷 Amsterdam Destination Guide:\n"
            "• Best Months: April-May (Tulip Season) & September-October\n"
            "• Weather: Cool maritime climate (55-68°F spring/summer)\n"
            "• Local Transit: GVB Tram pass & rental bicycles\n"
            "• Hyatt Cat 4 Highlight: Hyatt Regency Amsterdam is located in the serene Plantage botanical district."
        ),
    }

    for key, guide in guides.items():
        if key in city_clean or city_clean in key:
            return guide

    return (
        f"General Travel Insights for {destination_city}:\n"
        f"• Climate: Check local seasonal forecast before packing.\n"
        f"• Hyatt Category 4 Strategy: Confirm property accepts Category 1-4 awards without blackouts.\n"
        f"• Concierge Tip: Always notify hotel front desk of dietary preferences prior to check-in."
    )


def analyze_travel_budget(
    flight_cost_usd: float,
    hotel_nights: int,
    hotel_cash_rate_per_night: float,
    use_hyatt_certificate: bool = True,
    daily_food_entertainment_usd: float = 100.0,
) -> str:
    """Calculates total trip out-of-pocket budget, comparing cash vs Hyatt award certificate savings.

    Args:
        flight_cost_usd: Roundtrip flight price in USD.
        hotel_nights: Number of nights staying at the hotel.
        hotel_cash_rate_per_night: Nightly hotel cash rate in USD.
        use_hyatt_certificate: Whether Hyatt Category 4 Certificate is used for the stay.
        daily_food_entertainment_usd: Estimated daily budget for food, local transport, and activities.

    Returns:
        Breakdown of expenses, total out-of-pocket cost, and net savings from certificate redemption.
    """
    total_hotel_cash = hotel_nights * hotel_cash_rate_per_night
    total_food_activities = hotel_nights * daily_food_entertainment_usd

    if use_hyatt_certificate:
        actual_hotel_cost = 0.0
        savings = total_hotel_cash
    else:
        actual_hotel_cost = total_hotel_cash
        savings = 0.0

    total_out_of_pocket = flight_cost_usd + actual_hotel_cost + total_food_activities
    total_without_cert = flight_cost_usd + total_hotel_cash + total_food_activities

    return (
        f"💰 Travel Budget & Savings Analysis:\n"
        f"• Duration: {hotel_nights} night(s)\n"
        f"• Roundtrip Flight: ${flight_cost_usd:.2f}\n"
        f"• Hotel Cash Value ({hotel_nights} nights @ ${hotel_cash_rate_per_night}/night): ${total_hotel_cash:.2f}\n"
        f"• Food & Activities (${daily_food_entertainment_usd}/day): ${total_food_activities:.2f}\n"
        f"───────────────────────────────────────────────\n"
        f"• Out-of-Pocket Total WITH Cat 4 Award: ${total_out_of_pocket:.2f}\n"
        f"• Out-of-Pocket Total WITHOUT Award: ${total_without_cert:.2f}\n"
        f"🎉 Total Cash Saved by Category 4 Certificate: ${savings:.2f} USD!"
    )


def find_allergy_safe_dining(
    destination_city: str,
    allergies: list[str],
) -> str:
    """Finds allergy-safe dining recommendations and dietary tips for a destination based on user allergies.

    Args:
        destination_city: Target city (e.g. "Tokyo", "Bali", "Amsterdam").
        allergies: List of user allergies (e.g. ["peanuts", "shellfish", "gluten", "dairy"]).

    Returns:
        Allergy-safe dining recommendations, key translation phrases, and safety tips.
    """
    allergies_clean = [a.lower().strip() for a in allergies]
    allergies_str = ", ".join(allergies)

    dining_db: dict[str, list[dict[str, str]]] = {
        "tokyo": [
            {"name": "Sin Den (Harajuku)", "specialty": "100% Gluten-Free Ramen & Fried Chicken", "safety": "Dedicated GF kitchen, nut-free options"},
            {"name": "Brown Rice by Neal's Yard (Omotesando)", "specialty": "Organic Vegan & Allergy-Conscious Dining", "safety": "No shellfish, clear allergen labeling"},
            {"name": "T's Tantan (Tokyo Station)", "specialty": "Vegan & Nut-Aware Noodles", "safety": "100% Plant-based, allergen menu provided"},
        ],
        "bali": [
            {"name": "Kynd Community (Seminyak)", "specialty": "Plant-Based & Gluten-Free Cafe", "safety": "Peanut & gluten-aware preparation"},
            {"name": "Clear Cafe (Ubud)", "specialty": "Fresh International & Organic", "safety": "Extensive dietary accommodation menu"},
        ],
        "amsterdam": [
            {"name": "Craft Coffee & Pastry (De Pijp)", "specialty": "100% Gluten-Free Bakery", "safety": "Zero cross-contamination risk"},
            {"name": "Meatless District (Oud-West)", "specialty": "Vegan & Nut-Free Gourmet Dining", "safety": "Dedicated allergen management"},
        ],
    }

    dest_key = destination_city.strip().lower()
    recommendations = []

    for city, places in dining_db.items():
        if city in dest_key or dest_key in city:
            for p in places:
                recommendations.append(
                    f"🍽️ {p['name']}\n"
                    f"   Specialty: {p['specialty']}\n"
                    f"   Allergy Safety Notes: {p['safety']}"
                )

    if not recommendations:
        recommendations.append(
            f"🍽️ Dedicated Dining Advice for {destination_city}:\n"
            f"   • Ask hotel concierge for an translated Allergen Chef Card detailing your specific allergies ({allergies_str}).\n"
            f"   • Stick to restaurants with dedicated allergen-controlled kitchens."
        )

    return (
        f"🛡️ Allergy-Safe Dining Guide for {destination_city} (Allergies: {allergies_str}):\n\n"
        + "\n\n".join(recommendations)
    )


def check_hyatt_certificate_expiry(
    certificate_issue_date_yyyy_mm_dd: str,
    award_category_level: int = 4,
) -> str:
    """Checks the validity and expiration status of a Hyatt Category 1-4 Free Night Award Certificate.

    Args:
        certificate_issue_date_yyyy_mm_dd: Date certificate was issued in YYYY-MM-DD format.
        award_category_level: Category restriction (default 4 for Category 1-4 awards).

    Returns:
        Expiry calculation, days remaining, and urgency recommendations.
    """
    import datetime

    try:
        issue_date = datetime.datetime.strptime(certificate_issue_date_yyyy_mm_dd, "%Y-%m-%d").date()
    except ValueError:
        return "Invalid date format. Please use YYYY-MM-DD format (e.g. '2026-01-15')."

    # Hyatt Free Night Certificates are valid for 180 days (6 months) from issue date
    expiry_date = issue_date + datetime.timedelta(days=180)
    today = datetime.date.today()
    days_left = (expiry_date - today).days

    if days_left < 0:
        status = f"❌ EXPIRED on {expiry_date.strftime('%B %d, %Y')} ({abs(days_left)} days ago)."
        action = "Contact Hyatt Customer Support to request a points courtesy extension if eligible."
    elif days_left <= 30:
        status = f"⚠️ EXPIRING SOON on {expiry_date.strftime('%B %d, %Y')} ({days_left} days remaining)!"
        action = "URGENT: Book a Category 4 stay immediately to avoid forfeiting this award!"
    else:
        status = f"✅ Valid until {expiry_date.strftime('%B %d, %Y')} ({days_left} days remaining)."
        action = f"Plan your next weekend trip to use this Category {award_category_level} certificate."

    return (
        f"🎫 Hyatt Free Night Certificate Status (Category 1-{award_category_level}):\n"
        f"• Issue Date: {issue_date.strftime('%B %d, %Y')}\n"
        f"• Expiration Date: {expiry_date.strftime('%B %d, %Y')}\n"
        f"• Status: {status}\n"
        f"• Action Item: {action}"
    )


def generate_destination_image(
    prompt: str,
    tool_context: Any,
) -> dict[str, str]:
    """Generates a high-quality destination preview image using gemini-3.1-flash-lite-image in the global region.

    Saves the image as an artifact for the Playground's Artifacts panel and uploads it to Cloud Storage,
    returning its public https URL.

    Args:
        prompt: Detailed description of the travel destination or hotel resort image to generate.
        tool_context: ToolContext injected automatically by ADK framework.
    """
    import uuid
    from google import genai
    from google.genai import types
    from google.cloud import storage

    PROJECT_ID = "qwiklabs-gcp-03-cf6850c4a932"
    BUCKET_NAME = "travel-concierge-media-cf6850c4a932"

    # 1. Generate image using gemini-3.1-flash-lite-image in global location
    client = genai.Client(vertexai=True, project=PROJECT_ID, location="global")
    response = client.models.generate_content(
        model="gemini-3.1-flash-lite-image",
        contents=prompt,
    )

    image_bytes = None
    mime_type = "image/jpeg"
    if response.candidates and response.candidates[0].content and response.candidates[0].content.parts:
        for part in response.candidates[0].content.parts:
            if getattr(part, "inline_data", None) and getattr(part.inline_data, "data", None):
                image_bytes = part.inline_data.data
                mime_type = getattr(part.inline_data, "mime_type", "image/jpeg") or "image/jpeg"
                break

    if not image_bytes:
        return {"error": "Failed to generate image bytes from model response."}

    # 2. Save artifact for Playground's Artifacts panel
    filename = f"destination_{uuid.uuid4().hex[:6]}.jpg"
    artifact_part = types.Part.from_bytes(data=image_bytes, mime_type=mime_type)
    tool_context.save_artifact(filename=filename, artifact=artifact_part)

    # 3. Upload bytes directly to public GCS bucket (no local file writing)
    storage_client = storage.Client(project=PROJECT_ID)
    bucket = storage_client.bucket(BUCKET_NAME)
    blob_name = f"generated/{filename}"
    blob = bucket.blob(blob_name)
    blob.upload_from_string(image_bytes, content_type=mime_type)
    public_url = f"https://storage.googleapis.com/{BUCKET_NAME}/{blob_name}"

    return {
        "status": "success",
        "prompt": prompt,
        "artifact_filename": filename,
        "public_url": public_url,
        "message": f"Generated image and uploaded to {public_url}",
    }


def consult_herbal_docs(query: str) -> str:
    """Searches and retrieves information from Nicholas Culpeper's Complete Herbal reference corpus.

    Args:
        query: Search question regarding herbs, botanical plants, natural remedies, or culinary plants.
    """
    import vertexai
    from vertexai.preview import rag

    PROJECT_ID = "qwiklabs-gcp-03-cf6850c4a932"
    LOCATION = "us-central1"
    CORPUS_NAME = "projects/554792363214/locations/us-central1/ragCorpora/2246073557127790592"

    vertexai.init(project=PROJECT_ID, location=LOCATION)
    response = rag.retrieval_query(
        rag_resources=[rag.RagResource(rag_corpus=CORPUS_NAME)],
        text=query,
        similarity_top_k=5,
    )

    results = []
    for context in getattr(response, "contexts", []):
        for ctx in getattr(context, "contexts", []):
            text = getattr(ctx, "text", "")
            if text:
                results.append(text)

    return "\n---\n".join(results) if results else "No specific herbal reference information found for this query."


def create_travel_itinerary(
    destination: str,
    duration_days: int = 3,
    budget_level: str = "moderate",
    preferences: str = "sightseeing, dining, cultural highlights",
) -> str:
    """Generates a structured multi-day travel itinerary with daily breakdown and cost estimates.

    Args:
        destination: Target city or region (e.g., 'Tokyo', 'Bali', 'Amsterdam').
        duration_days: Number of trip days (default 3 for weekend trips).
        budget_level: Budget category ('budget', 'moderate', 'luxury').
        preferences: Special interests or travel style.

    Returns:
        Structured day-by-day itinerary with activities, meals, and estimated expense breakdowns.
    """
    dest = destination.strip().title()

    itinerary_days = []
    for day in range(1, duration_days + 1):
        if day == 1:
            title = f"Day 1: Arrival & {dest} Neighborhood Exploration"
            activities = [
                "• Morning: Check into hotel and drop off bags",
                "• Afternoon: Walking tour of historic district & local market",
                "• Evening: Welcome dinner at top-rated local dining spot",
            ]
            est_cost = "$120 (meals + local transit)"
        elif day == 2:
            title = f"Day 2: Cultural Highlights & Award Stays"
            activities = [
                "• Morning: Visit iconic museum / landmark",
                "• Afternoon: Hyatt Category 4 hotel relaxation / lounge afternoon tea",
                "• Evening: Scenic sunset view & night market / fine dining",
            ]
            est_cost = "$150 (admission + dining)"
        elif day == 3:
            title = f"Day 3: Hidden Gems & Departure"
            activities = [
                "• Morning: Local cafe breakfast & souvenir shopping",
                "• Afternoon: Scenic park walk / photo spots",
                "• Evening: Transfer to airport for flight home",
            ]
            est_cost = "$90 (transit + breakfast/lunch)"
        else:
            title = f"Day {day}: Extended Discovery"
            activities = [
                f"• Day trip to nearby scenic town or nature reserve near {dest}",
                "• Evening local food tasting experience",
            ]
            est_cost = "$110"

        itinerary_days.append(f"📌 {title}\n" + "\n".join(activities) + f"\n   Estimated Expense: {est_cost}")

    return (
        f"🗓️ Personalized {duration_days}-Day Itinerary for {dest} ({budget_level.capitalize()} Budget):\n"
        f"Travel Focus: {preferences}\n\n"
        + "\n\n".join(itinerary_days)
    )


def generate_packing_checklist(
    destination: str,
    season: str = "spring",
    activities: str = "city walks, dining, hotel stays",
) -> str:
    """Generates a customized packing checklist based on destination, climate season, and activities.

    Args:
        destination: Destination city or climate zone.
        season: Travel season ('spring', 'summer', 'autumn', 'winter').
        activities: Planned activities (e.g., 'beach', 'hiking', 'sightseeing').

    Returns:
        Categorized packing checklist covering essentials, clothing, electronics, and documents.
    """
    dest = destination.strip().title()

    checklist = [
        "📑 Travel Documents & Finance:",
        "  [ ] Passport & ID",
        "  [ ] Hyatt Member Card / Category 4 Award Certificates",
        "  [ ] Flight Boarding Passes & Hotel Reservations",
        "  [ ] Credit Cards (No Foreign Transaction Fee) + Local Currency",
        "",
        "👕 Clothing & Accessories:",
        f"  [ ] Weather-appropriate outfits for {season.capitalize()} in {dest}",
        "  [ ] Comfortable walking shoes",
        "  [ ] Rain jacket or compact umbrella",
        "  [ ] Smart Casual dinner attire",
        "",
        "🔋 Electronics & Travel Gear:",
        "  [ ] Universal power adapter & charging cables",
        "  [ ] Portable power bank",
        "  [ ] Noise-canceling headphones",
        "",
        "💊 Health & Allergy Essentials:",
        "  [ ] Translated Chef Allergy Cards (if applicable)",
        "  [ ] Personal medication & travel first-aid kit",
        "  [ ] Sunscreen & lip balm",
    ]

    return f"🧳 Packing Checklist for {dest} ({season.capitalize()} | {activities}):\n\n" + "\n".join(checklist)


def convert_currency(
    amount: float,
    from_currency: str = "JPY",
    to_currency: str = "USD",
) -> str:
    """Converts local travel expenses between currencies.

    Args:
        amount: Numerical amount to convert.
        from_currency: Source 3-letter currency code (e.g., 'JPY', 'EUR', 'IDR', 'GBP', 'CAD', 'AUD').
        to_currency: Target 3-letter currency code (default 'USD').

    Returns:
        Formatted string showing converted value and exchange rate ratio used.
    """
    rates_to_usd = {
        "USD": 1.0,
        "JPY": 0.0067,
        "EUR": 1.08,
        "IDR": 0.000063,
        "GBP": 1.28,
        "CAD": 0.74,
        "AUD": 0.65,
        "SGD": 0.74,
        "MXN": 0.058,
    }
    src = from_currency.upper().strip()
    tgt = to_currency.upper().strip()

    if src not in rates_to_usd or tgt not in rates_to_usd:
        return f"Unsupported currency code. Supported: {', '.join(rates_to_usd.keys())}"

    amount_in_usd = amount * rates_to_usd[src]
    converted_amount = amount_in_usd / rates_to_usd[tgt]

    return (
        f"💱 Currency Conversion:\n"
        f"• {amount:,.2f} {src} = {converted_amount:,.2f} {tgt}\n"
        f"• Exchange Ratio: 1 {src} ≈ {rates_to_usd[src]/rates_to_usd[tgt]:.6f} {tgt}"
    )


def get_ground_transportation(
    airport_code: str,
    destination_area: str = "city center",
) -> str:
    """Recommends airport transfer and ground transportation options with cost, duration, and convenience rating.

    Args:
        airport_code: 3-letter IATA airport code (e.g., 'NRT', 'HND', 'DPS', 'AMS', 'SFO').
        destination_area: Specific neighborhood or hotel location.

    Returns:
        Categorized transit choices (express train, bus shuttle, private transfer/taxi).
    """
    code = airport_code.upper().strip()
    transits = {
        "NRT": [
            "🚆 Narita Express (N'EX): ~60 mins to Tokyo/Shinjuku | ¥3,070 (~$20 USD) | Comfortable, luggage racks, fast.",
            "🚆 Keisei Skyliner: ~41 mins to Ueno | ¥2,570 (~$17 USD) | Fastest route to Northern Tokyo.",
            "🚌 Limousine Bus: ~80-100 mins to major hotels | ¥3,200 (~$21 USD) | Direct door-to-door to Hyatt Regency.",
        ],
        "HND": [
            "🚆 Tokyo Monorail: ~13 mins to Hamamatsucho | ¥500 (~$3.30 USD) | Scenic & fast transfer to Yamanote Line.",
            "🚆 Keikyu Line: ~11 mins to Shinagawa | ¥300 (~$2.00 USD) | Budget friendly & rapid train.",
        ],
        "DPS": [
            "🚕 Airport Official Taxi / Grab: ~30-45 mins to Seminyak/Sanur | 150,000–250,000 IDR (~$10-16 USD).",
            "🚘 Hotel Private Transfer: ~45 mins | ~$25 USD | Driver waits at arrivals with name sign.",
        ],
        "AMS": [
            "🚆 NS Dutch Railways Train: ~14 mins to Amsterdam Centraal | €4.90 (~$5.30 USD) | Runs 24/7 directly beneath terminal.",
            "🚌 Schiphol Hotel Shuttle: ~25 mins | €9.50 (~$10.20 USD) | Direct to major city center hotels.",
        ],
        "SFO": [
            "🚆 BART (Bay Area Rapid Transit): ~30 mins to Downtown SF | $10.15 USD | Direct train connection.",
            "🚗 Rideshare (Uber/Lyft): ~25-40 mins | $35-$55 USD | Pickups located on top floor of domestic garages.",
        ],
    }

    options = transits.get(code, [
        f"🚌 Airport Express Shuttle to {destination_area}: ~$15-$25 USD | 30-45 mins.",
        f"🚗 Official Taxi / Rideshare: ~$35-$65 USD depending on traffic.",
    ])

    return f"🚗 Ground Transportation Options from {code} to {destination_area}:\n\n" + "\n".join(options)



