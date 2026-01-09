import httpx
from fastapi import HTTPException
from app.core.config import settings

async def fetch_repo(owner: str, repo: str):
    url = f"{settings.GITHUB_API_BASE}/repos/{owner}/{repo}"
    async with httpx.AsyncClient(timeout=5) as client:
        response = await client.get(url)

    if response.status_code == 404:
        raise HTTPException(status_code=404, detail="Repository not found")
    if response.status_code != 200:
        raise HTTPException(status_code=503, detail="GitHub API unavailable")

    data = response.json()
    return {
        "name": data["name"],
        "owner": data["owner"]["login"],
        "stars": data["stargazers_count"],
        "forks": data["forks_count"],
        "open_issues": data["open_issues_count"],
        "description": data["description"],
    }
