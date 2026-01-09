import pytest
from app.services.github import fetch_repo

@pytest.mark.asyncio
async def test_fetch_repo_not_found():
    with pytest.raises(Exception):
        await fetch_repo("invalid", "invalid")
