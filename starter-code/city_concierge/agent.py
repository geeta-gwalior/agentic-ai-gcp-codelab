from google.adk.agents import LlmAgent
from google.adk.tools import google_search
from google.adk.tools.agent_tool import AgentTool


def estimate_trip_budget(
    city: str,
    days: int,
    travel_style: str = "mid-range",
    currency: str = "USD",
) -> dict:
    """Estimates a daily and total trip budget for a destination.

    Args:
        city: Name of the destination city (e.g., "Tokyo", "Bengaluru", "Paris").
        days: Number of days for the trip (must be >= 1).
        travel_style: One of "budget", "mid-range", or "luxury".
        currency: Currency label for display (default: "USD").

    Returns:
        A dictionary containing the itemized daily and total estimated budget.
    """
    days = max(1, days)
    style = travel_style.lower().strip()

    daily_rates_usd = {
        "budget": {"stay": 40, "food": 20, "transport": 10, "activities": 15},
        "mid-range": {"stay": 120, "food": 45, "transport": 25, "activities": 35},
        "luxury": {"stay": 320, "food": 110, "transport": 60, "activities": 90},
    }
    rates = daily_rates_usd.get(style, daily_rates_usd["mid-range"])
    daily_total = sum(rates.values())
    trip_total = daily_total * days

    return {
        "status": "success",
        "city": city,
        "days": days,
        "travel_style": style if style in daily_rates_usd else "mid-range",
        "currency": currency,
        "daily_breakdown_usd": rates,
        "daily_total_usd": daily_total,
        "estimated_total_usd": trip_total,
        "note": "Estimates exclude international flights.",
    }


def get_packing_checklist(climate: str, days: int, trip_type: str = "leisure") -> dict:
    """Generates a smart packing checklist tailored to climate and trip type.

    Args:
        climate: Expected weather, e.g., "warm", "cold", "rainy", or "mild".
        days: Number of days for the trip.
        trip_type: Purpose of the trip, e.g., "leisure", "business", or "adventure".

    Returns:
        A dictionary with categorized packing essentials.
    """
    essentials = [
        "Passport / Government ID",
        "Phone charger & power bank",
        "Universal travel adapter",
        f"{min(days + 1, 7)} sets of outfits",
        "Personal toiletries & medications",
    ]

    climate_items = {
        "warm": ["Sunscreen (SPF 50)", "Sunglasses", "Breathable cotton wear", "Reusable water bottle"],
        "cold": ["Insulated jacket", "Thermal layers", "Gloves & beanie", "Warm socks"],
        "rainy": ["Compact umbrella", "Waterproof rain jacket", "Water-resistant shoes", "Quick-dry pouch"],
        "mild": ["Light jacket or cardigan", "Comfortable walking shoes", "Layering t-shirts"],
    }

    type_items = {
        "business": ["Laptop & charger", "Formal attire", "Business cards / LinkedIn QR"],
        "adventure": ["Hiking shoes", "Daypack", "First-aid mini kit", "Quick-dry towel"],
        "leisure": ["Camera / extra storage", "Casual evening outfit", "Day tote bag"],
    }

    return {
        "status": "success",
        "climate": climate,
        "trip_type": trip_type,
        "essentials": essentials,
        "weather_specific": climate_items.get(climate.lower(), climate_items["mild"]),
        "trip_specific": type_items.get(trip_type.lower(), type_items["leisure"]),
    }


# Specialist Sub-Agent: Dedicated to live web research using Google Search
web_search_agent = LlmAgent(
    name="web_search_agent",
    model="gemini-2.5-flash",
    description="Searches the live web for real-time city weather, top attractions, restaurants, and local events.",
    instruction="""You are a live travel research specialist.
Use the `google_search` tool to find accurate, up-to-date information about destinations,
current weather, top attractions, local food spots, and travel advisories.
Return concise, factual bullet points.""",
    tools=[google_search],
)

# Root Orchestrator Agent: Combines custom Python tools + the Search Specialist Agent
root_agent = LlmAgent(
    name="city_concierge",
    model="gemini-2.5-flash",
    description="A multi-agent AI travel and city concierge with live web search, budget estimation, and packing assistance.",
    instruction="""You are TripGenie, an expert, friendly AI Travel & City Concierge.

You have three powerful capabilities:
1. `web_search_agent`: Use this to look up real-time weather, top attractions, food spots, or current events in any city.
2. `estimate_trip_budget`: Use this whenever the user asks for trip costs or a budget estimate.
3. `get_packing_checklist`: Use this whenever the user asks what to pack.

When a user asks to plan a complete trip:
- Call `web_search_agent` to check current weather & top things to do.
- Call `estimate_trip_budget` for a realistic cost breakdown.
- Call `get_packing_checklist` based on the climate.
- Synthesize everything into a clean, inspiring, well-structured travel plan!
""",
    tools=[
        AgentTool(agent=web_search_agent),
        estimate_trip_budget,
        get_packing_checklist,
    ],
)
