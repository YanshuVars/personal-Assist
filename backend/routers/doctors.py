"""
Nearby Doctor Finder router — Google Maps Places API integration.
"""
from fastapi import APIRouter, Header, HTTPException, Query
from typing import Optional
import httpx
import os

from services.firebase_service import get_user_id

router = APIRouter()

GOOGLE_MAPS_API_KEY = os.getenv("GOOGLE_MAPS_API_KEY", "")


@router.get("/nearby")
async def find_nearby_doctors(
    specialty: str = Query(default="General Physician"),
    lat: float = Query(default=28.5355),
    lng: float = Query(default=77.3910),
    radius: int = Query(default=5000),
    authorization: str = Header(...)
):
    """Find nearby doctors using Google Maps Places API."""
    try:
        token = authorization.replace("Bearer ", "")
        user_id = get_user_id(token)
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid authentication token")

    if not GOOGLE_MAPS_API_KEY:
        raise HTTPException(status_code=503, detail="Google Maps API key not configured")

    # Search query combining specialty with "doctor"
    search_query = f"{specialty} doctor"

    async with httpx.AsyncClient() as client:
        # Try nearby search first
        response = await client.get(
            "https://maps.googleapis.com/maps/api/place/nearbysearch/json",
            params={
                "location": f"{lat},{lng}",
                "radius": radius,
                "keyword": search_query,
                "type": "doctor",
                "key": GOOGLE_MAPS_API_KEY,
            }
        )
        data = response.json()
        results = data.get("results", [])
        fallback_used = False

        # Fallback: if no nearby results, search more broadly
        if len(results) < 5:
            response = await client.get(
                "https://maps.googleapis.com/maps/api/place/textsearch/json",
                params={
                    "query": f"best {search_query} near me",
                    "location": f"{lat},{lng}",
                    "radius": 50000,
                    "key": GOOGLE_MAPS_API_KEY,
                }
            )
            data = response.json()
            results = data.get("results", [])
            fallback_used = True

    # Format results
    doctors = []
    for place in results[:10]:
        location = place.get("geometry", {}).get("location", {})

        # Calculate rough distance
        import math
        dlat = math.radians(location.get("lat", 0) - lat)
        dlng = math.radians(location.get("lng", 0) - lng)
        a = math.sin(dlat/2)**2 + math.cos(math.radians(lat)) * math.cos(math.radians(location.get("lat", 0))) * math.sin(dlng/2)**2
        distance_km = round(6371 * 2 * math.atan2(math.sqrt(a), math.sqrt(1-a)), 1)

        doctors.append({
            "place_id": place.get("place_id", ""),
            "name": place.get("name", "Unknown"),
            "specialty": specialty,
            "rating": place.get("rating", 0),
            "review_count": place.get("user_ratings_total", 0),
            "address": place.get("vicinity", place.get("formatted_address", "")),
            "distance_km": distance_km,
            "lat": location.get("lat"),
            "lng": location.get("lng"),
            "maps_url": f"https://www.google.com/maps/place/?q=place_id:{place.get('place_id', '')}",
        })

    return {
        "success": True,
        "doctors": doctors,
        "total_results": len(doctors),
        "fallback_used": fallback_used,
        "fallback_reason": "No results within radius — showing broader area" if fallback_used else None,
    }
