from typing import Literal

from pydantic import BaseModel, Field


Tag = Literal["protein", "carbs", "fiber", "vegetarian", "vegan"]


class AIProcessRequest(BaseModel):
    text: str = Field(min_length=1, max_length=4000)


class RecipeDraft(BaseModel):
    name: str
    prepMinutes: int
    tags: list[Tag]
    ingredients: list[str]
    steps: list[str]
