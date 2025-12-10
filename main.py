from datetime import datetime, timezone
from fastapi import FastAPI
from pydantic import BaseModel

from middleware import LoggingMiddleware


class SummaryRequest(BaseModel):
    text: str


class SummaryResponse(BaseModel):

    summary: str
    timestamp: str
    word_count: int 

app = FastAPI(
    title="Summary API",
    description="API para generar resúmenes de texto (primeras 10 palabras)",
    version="1.0.0"
)

app.add_middleware(LoggingMiddleware)


@app.post("/summaries", response_model=SummaryResponse)
async def create_summary(request: SummaryRequest) -> SummaryResponse:

    
    text = request.text

    words = text.split()

    first_ten_words = words[:10]
    

    summary = " ".join(first_ten_words)

    timestamp = datetime.now(timezone.utc).isoformat()

    word_count = len(first_ten_words)

    return SummaryResponse(
        summary=summary,
        timestamp=timestamp,
        word_count=word_count
    )


@app.get("/health")
async def health_check():

    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="0.0.0.0", port=8080, reload=True)
