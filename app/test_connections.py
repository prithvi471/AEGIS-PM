import asyncio
import httpx
import os
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), "aegis-pm", ".env"))

JIRA_BASE_URL = os.getenv("JIRA_BASE_URL")
JIRA_EMAIL = os.getenv("JIRA_EMAIL")
JIRA_API_TOKEN = os.getenv("JIRA_API_TOKEN")
JIRA_PROJECT_KEY = os.getenv("JIRA_PROJECT_KEY")
SLACK_WEBHOOK_URL = os.getenv("SLACK_WEBHOOK_URL")

async def test_jira():
    print("\n🔍 Testing Jira connection...")
    jql = f'project = "{JIRA_PROJECT_KEY}" AND status = "In Progress"'
    try:
        async with httpx.AsyncClient() as client:
            r = await client.get(
                f"{JIRA_BASE_URL}/rest/api/3/search",
                params={"jql": jql, "maxResults": 5},
                auth=(JIRA_EMAIL, JIRA_API_TOKEN),
                timeout=10,
            )
            if r.status_code == 200:
                data = r.json()
                total = data.get("total", 0)
                print(f"✅ Jira connected! Found {total} 'In Progress' issues in {JIRA_PROJECT_KEY}")
                for issue in data.get("issues", [])[:3]:
                    print(f"   → {issue['key']}: {issue['fields']['summary'][:50]}")
            else:
                print(f"❌ Jira error {r.status_code}: {r.text[:200]}")
    except Exception as e:
        print(f"❌ Jira connection failed: {e}")

async def test_slack():
    print("\n💬 Testing Slack connection...")
    try:
        async with httpx.AsyncClient() as client:
            r = await client.post(
                SLACK_WEBHOOK_URL,
                json={"text": "🛡️ *Aegis PM* — Connection test successful! System is online."},
                timeout=10,
            )
            if r.status_code == 200:
                print("✅ Slack connected! Check your Slack channel for a test message.")
            else:
                print(f"❌ Slack error {r.status_code}: {r.text}")
    except Exception as e:
        print(f"❌ Slack connection failed: {e}")

async def main():
    print("=" * 50)
    print("  AEGIS PM — CONNECTION TEST")
    print("=" * 50)
    await test_jira()
    await test_slack()
    print("\n" + "=" * 50)

asyncio.run(main())