"""Preference API routes."""

from fastapi import APIRouter

router = APIRouter()


@router.get("/")
def get_preferences() -> dict:
    return {"importance_threshold": 0.7, "priority_contacts": []}

