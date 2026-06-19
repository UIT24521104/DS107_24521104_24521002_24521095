from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field


class EventCreate(BaseModel):
    product_id: int
    timestamp: date
    historical_sold: int = Field(ge=0)
    liked_count: int = Field(ge=0)
    cmt_count: int = Field(ge=0)
    stock: int = Field(ge=0)
    rating_star: float = Field(ge=0.0, le=5.0)
    rating_count: int = Field(ge=0)
    one_rating: int = Field(ge=0)
    two_rating: int = Field(ge=0)
    three_rating: int = Field(ge=0)
    four_rating: int = Field(ge=0)
    five_rating: int = Field(ge=0)


class EventResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    event_id: int
    product_id: int
    timestamp: date
    historical_sold: int
    liked_count: int
    cmt_count: int
    stock: int
    rating_star: float
    rating_count: int
    one_rating: int
    two_rating: int
    three_rating: int
    four_rating: int
    five_rating: int
    created_at: datetime


class ScoreInsight(BaseModel):
    score: float
    percentile: float
    rank: int
    tier: str
    tier_label: str
    top_percent: int
    description: str
    delta_engagement: float | None = None
    score_delta: float | None = None


class PredictionScores(BaseModel):
    score_cmt: float
    score_liked: float
    cmt: ScoreInsight
    liked: ScoreInsight


class EventCreateResponse(BaseModel):
    event_id: int
    prediction: PredictionScores | None = None
