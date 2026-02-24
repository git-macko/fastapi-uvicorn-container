# app/api.py
from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional
from .models import Event
from .storage import store

router = APIRouter()

@router.post("/events", status_code=201)
async def create_event(event: Event):
    try:
        store.add(event)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))
    return {"message": "event stored"}

@router.get("/events", response_model=List[Event])
async def get_events(
    type: Optional[str] = Query(None),
    user: Optional[str] = Query(None),
):
    return store.list(type=type, user=user)

@router.get("/stats")
async def get_stats():
    return store.stats()