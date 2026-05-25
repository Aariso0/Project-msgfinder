"""Reply API routes."""

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class ReplyDraftRequest(BaseModel):
    contact: str
    intent: str


@router.post("/draft")
def draft_reply(request: ReplyDraftRequest) -> dict[str, str]:
    return {"contact": request.contact, "draft": request.intent}

