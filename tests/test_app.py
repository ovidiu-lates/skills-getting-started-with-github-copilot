import asyncio

import httpx
from httpx import ASGITransport, AsyncClient

from src.app import app


def test_unregister_participant_removes_email():
    async def run_test():
        transport = ASGITransport(app=app)
        async with AsyncClient(transport=transport, base_url="http://testserver") as client:
            activity_name = "Chess Club"
            email = "newstudent@mergington.edu"

            signup_response = await client.post(
                f"/activities/{activity_name}/signup?email={email}"
            )
            assert signup_response.status_code == 200

            unregister_response = await client.delete(
                f"/activities/{activity_name}/signup?email={email}"
            )

            assert unregister_response.status_code == 200
            assert "Unregistered" in unregister_response.json()["message"]

            activities = (await client.get("/activities")).json()
            assert email not in activities[activity_name]["participants"]

    asyncio.run(run_test())
