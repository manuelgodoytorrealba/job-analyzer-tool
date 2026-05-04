from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from app.routers import jobs, applications, analytics
from app.core.database import Base, engine

app = FastAPI()

# static
app.mount("/static", StaticFiles(directory="static"), name="static")

# favicon
@app.get("/favicon.ico", include_in_schema=False)
async def favicon():
    return FileResponse("static/favicon.ico")

# DB
Base.metadata.create_all(bind=engine)

# routers
app.include_router(jobs.router, prefix="/jobs", tags=["Jobs"])
app.include_router(applications.router, prefix="/applications", tags=["Applications"])
app.include_router(analytics.router, prefix="/analytics", tags=["Analytics"])


@app.get("/")
def root():
    return {"message": "Job Analyzer running"}