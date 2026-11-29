
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, HttpUrl
from summarizer import summarize

app = FastAPI(
    title="AI Website Summarizer API",
    description="API for summarising website content using AI",
    version="1.0"
)

# Allow the frontend to communicate with this API.
# We will restrict this to your deployed website later.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["POST"],
    allow_headers=["Content-Type"],
)


class SummaryRequest(BaseModel):
    url: HttpUrl


@app.get("/")
def home():
    return {
        "message": "AI Website Summarizer API is running"
    }


@app.post("/summarize")
def create_summary(request: SummaryRequest):
    try:
        result = summarize(str(request.url))

        if result.startswith("Could not fetch website:"):
            raise HTTPException(
                status_code=400,
                detail=result
            )

        return {
            "summary": result
        }

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to generate the summary. Please try again."
        )
