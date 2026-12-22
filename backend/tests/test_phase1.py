import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from fastapi.testclient import TestClient

# Set these before importing main, which initializes the database.
tmp = tempfile.TemporaryDirectory()
os.environ.update(DATABASE_URL=f"sqlite:///{Path(tmp.name).as_posix()}/tests.db",
                  GEMINI_API_KEY="", REDIS_URL="", GITHUB_API_KEY="", JWT_SECRET="test-only")
from main import app
from database import engine, Base

if engine.url.database != os.environ["DATABASE_URL"].removeprefix("sqlite:///"):
    raise RuntimeError("Integration tests require their own temporary database")


def tearDownModule():
    engine.dispose()
    tmp.cleanup()


class PortfolioTests(unittest.TestCase):
    def setUp(self):
        Base.metadata.drop_all(engine)
        Base.metadata.create_all(engine)
        self.client = TestClient(app)
        self.addCleanup(self.client.close)

    def demo(self):
        token = self.client.post("/auth/demo").json()["access_token"]
        headers = {"Authorization": "Bearer " + token}
        return headers, self.client.get("/auth/me", headers=headers).json()

    def test_signup_and_login(self):
        account = dict(email="alex@example.com", password="example-password", username="alex")
        signup = lambda **data: self.client.post("/auth/signup", json={**account, **data})
        self.assertEqual(signup(username="demo").status_code, 400)
        self.assertEqual(signup().status_code, 200)
        self.assertEqual(signup(email="second@example.com").status_code, 409)
        login = dict(username=account["email"], password=account["password"])
        self.assertIn("access_token", self.client.post("/auth/login", data=login).json())
        login["password"] = "wrong"
        self.assertEqual(self.client.post("/auth/login", data=login).status_code, 401)
        self.assertEqual(self.client.get("/portfolio/alex/resume").status_code, 200)

    def test_demo_ownership(self):
        a, first = self.demo()
        b, second = self.demo()
        self.assertNotEqual(first["username"], second["username"])
        self.assertNotEqual(first["username"], "demo")
        project = dict(title="Unique", description="A new project", tech_stack=["Go"])
        created = self.client.post("/projects/", headers=a, json=project).json()
        self.assertEqual(self.client.get("/projects/" + str(created["id"]), headers=b).status_code, 404)
        self.assertEqual(len(self.client.get("/projects/", headers=b).json()), 2)
        self.assertEqual(len(self.client.get("/projects/", headers=a).json()), 3)
        self.assertIn("score", self.client.post("/ai/analyze", headers=a).json())
        login = dict(username=first["email"], password="demopassword")
        self.assertEqual(self.client.post("/auth/login", data=login).status_code, 401)

    def test_public_profile_and_pdf(self):
        headers, user = self.demo()
        path = "/portfolio/" + user["username"]
        profile = self.client.get(path + "/public").json()
        self.assertNotIn("hashed_password", profile)
        self.assertEqual(len(profile["skills"]), 6)
        self.assertEqual(self.client.get("/portfolio/analytics/me", headers=headers).json()["total_views"], 1)
        pdf = self.client.get(path + "/resume")
        self.assertEqual(pdf.headers["content-type"], "application/pdf")
        self.assertTrue(pdf.content.startswith(b"%PDF-"))
        self.assertTrue(pdf.content.rstrip().endswith(b"%%EOF"))

    def test_offline_chat_and_enhancement(self):
        headers, user = self.demo()
        query = dict(question="What projects?", user_id=user["id"])
        response = self.client.post("/ai/chat", json=query)
        self.assertIn("Drift Monitor", response.json()["answer"])
        query["user_id"] = 999
        self.assertEqual(self.client.post("/ai/chat", json=query).status_code, 404)
        self.assertEqual(self.client.post("/ai/enhance", headers=headers, json={"text":"test"}).status_code, 503)

    def test_private_endpoints(self):
        for path in ["/projects/", "/skills/", "/auth/me", "/repos/", "/portfolio/analytics/me"]:
            self.assertEqual(self.client.get(path).status_code, 401)
        self.assertEqual(self.client.get("/auth/me", headers={"Authorization":"Bearer invalid"}).status_code, 401)

    @patch("services.github_service.requests.get")
    def test_github_import_without_ai(self, get):
        get.return_value.status_code = 200
        get.return_value.json.return_value = {"name": "portfolio", "language": "Python"}
        payload = {"repo_url":"https://github.com/example/portfolio"}
        result = self.client.post("/analyze-github", json=payload).json()
        self.assertEqual(result["repository"]["name"], "portfolio")
        self.assertIn("unavailable", result["analysis"])
