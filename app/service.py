import string
import random

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models import URLModel as Model


async def create_short_url(session: AsyncSession, original_url: str) -> Model:
    short_id = generate_short_id()

    url = Model(short_id=short_id, original_url=original_url)

    session.add(url)
    await session.commit()
    await session.refresh(url)

    return url


async def get_by_short_id(session: AsyncSession, short_id: str) -> Model | None:
    query = select(Model).filter(Model.short_id == short_id)
    res = await session.execute(query)
    return res.scalar_one_or_none()


async def increment_click(session: AsyncSession, url: Model):
    url.clicks += 1
    await session.commit()


def generate_short_id(length: int = 6) -> str:
    alphabet = string.ascii_letters + string.digits
    return "".join(random.choices(alphabet, k=length))
