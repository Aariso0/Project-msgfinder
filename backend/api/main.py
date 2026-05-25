"""FastAPI entry point."""

from fastapi import FastAPI

from backend.api.routes import messages, preferences, replies

app = FastAPI(title="MsgFinder", version="0.1.0")
app.include_router(messages.router, prefix="/messages", tags=["messages"])
app.include_router(replies.router, prefix="/replies", tags=["replies"])
app.include_router(preferences.router, prefix="/preferences", tags=["preferences"])


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}

