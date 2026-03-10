from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import FastAPI, Depends, HTTPException
from fastapi.responses import RedirectResponse
from sqlalchemy.ext.asyncio import AsyncSession

from app import service, schemas
from app.db import db_helper
from app.models import *


@asynccontextmanager
async def lifespan(app: FastAPI):
    await db_helper.create_tables()
    yield


app = FastAPI(lifespan=lifespan)


@app.post("/shorten", response_model=schemas.URLResponse)
async def shorten(
    data: schemas.URLCreate,
    session: Annotated[AsyncSession, Depends(db_helper.session_dependency)],
):
    url = await service.create_short_url(session, data.url)
    return {"short_id": url.short_id}


@app.get("/{short_id}")
async def redirect(
    short_id: str,
    session: Annotated[AsyncSession, Depends(db_helper.session_dependency)],
):
    url = await service.get_by_short_id(session, short_id)

    if not url:
        raise HTTPException(status_code=404, detail="URL not found")

    await service.increment_click(session, url)

    return RedirectResponse(url.original_url)


@app.get("/stats/{short_id}", response_model=schemas.URLStats)
async def stats(
    short_id: str,
    session: Annotated[AsyncSession, Depends(db_helper.session_dependency)],
):
    url = await service.get_by_short_id(session, short_id)

    if not url:
        raise HTTPException(status_code=404)

    return {"short_id": url.short_id, "clicks": url.clicks}
