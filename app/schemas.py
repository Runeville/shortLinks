from pydantic import BaseModel


class URLCreate(BaseModel):
    url: str


class URLResponse(BaseModel):
    short_id: str


class URLStats(BaseModel):
    short_id: str
    clicks: int
