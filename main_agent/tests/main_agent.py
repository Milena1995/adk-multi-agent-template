#!/usr/bin/env python3
"""
Simple functional test for Main Agent
"""
import json
import os
import sys
from pathlib import Path
from dotenv import load_dotenv
from google.adk.runners import InMemoryRunner
from google.genai import types

# Add the project root to Python path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../..'))


def load_environment():
    """Load .env file and check API key"""
    env_path = Path(__file__).resolve().parents[1] / ".env"

    if env_path.exists():
        load_dotenv(dotenv_path=env_path)
        print(f"✅ Environment loaded from: {env_path}")
        print(f"🔑 API Key found: {'GOOGLE_API_KEY' in os.environ}")
        return True
    else:
        print(f"⚠️ No .env file found at: {env_path}")
        return False


def test_agent():
    """Test the main agent execution"""
    print("\n🚀 Testing agent execution\n" + "-" * 40)

    try:
        # Import and setup
        from project_starter import root_agent
        runner = InMemoryRunner(root_agent)

        # Test input
        input_data = {
            "text": "Hello, how are you today?",
            "target_language": "french",
            "source_language": "english",
            "preserve_formatting": True
        }

        # Create session
        session = runner.session_service.create_session(
            app_name="InMemoryRunner",
            user_id="test_user",
            session_id="test_session"
        )
        session.state["mcp_session_id"] = "test_session"
        print("✅ Session created")

        # Run agent
        content = types.Content(
            role='user',
            parts=[types.Part(text=json.dumps(input_data))]
        )

        print("🔄 Running agent...")
        events = list(runner.run(
            user_id="test_user",
            session_id="test_session",
            new_message=content
        ))

        # Get response
        response_found = False
        for event in events:
            if event.is_final_response() and event.content:
                response = event.content.parts[0].text
                print(f"📄 Agent response:\n{response}")
                response_found = True
                break

        if not response_found:
            print("❌ No response from agent")
            return False

        print("✅ Test completed successfully")
        return True

    except Exception as e:
        print(f"❌ Test failed: {e}")
        return False


def main():
    """Run all tests"""
    print("🚀 Main Agent Test Suite\n" + "=" * 50)

    # Load environment
    load_environment()

    # Run test
    success = test_agent()

    # Results
    print(f"\n📊 Result: {'✅ PASSED' if success else '❌ FAILED'}")

    return success


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)