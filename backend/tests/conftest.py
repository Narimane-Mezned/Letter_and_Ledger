import os

os.environ["LETTERLEDGER_DATABASE_URL"] = "postgresql+asyncpg://test:test@127.0.0.1:1/test"
os.environ["LETTERLEDGER_ENVIRONMENT"] = "test"
