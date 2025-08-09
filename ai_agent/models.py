from typing import List
from pydantic import BaseModel, Field

class Queries(BaseModel):
    query_information: str = Field(description="The query that is scraped.")
    query_rank: int = Field(description="How important is this information based on 1-10")

class AiAgentReportResult(BaseModel):
    queries_response: List[Queries] = Field(description="All of the information returned")