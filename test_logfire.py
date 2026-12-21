
from dotenv import load_dotenv
load_dotenv(override=True)

import logfire

logfire.configure(
    service_name="guard-lab",
    send_to_logfire="if-token-present",
    console=logfire.ConsoleOptions()
)

logfire.info("Guard Lab connection test started")

with logfire.span("test agent execution"):
    logfire.info("Testing Logfire integration")
    logfire.warn("This is a sample warning")

logfire.force_flush()

print("Logfire test completed.")
