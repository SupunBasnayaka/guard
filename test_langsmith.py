
from dotenv import load_dotenv
load_dotenv(override=True)

import time
from langsmith import traceable

@traceable(name="langsmith_connection_test")
def test_trace():
    return {
        "status": "connected",
        "message": "Guard Lab tracing test"
    }

if __name__ == "__main__":
    result = test_trace()
    print("Test execution:", result)
    time.sleep(3)
    print("Check LangSmith Tracing for the test run.")
