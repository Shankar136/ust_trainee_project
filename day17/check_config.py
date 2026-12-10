import os
from api import create_app

for name in ["DevelopmentConfig", "TestConfig", "ProductionConfig"]:
    app = create_app(f"config.{name}")
    print(name, "Debug:", app.debug, "Testing:", app.testing)

# Test missing production configuration.
os.environ.pop("DATABASE_URL", None)

try:
    create_app("config.ProductionConfig")
except KeyError as e:
    print("Missing configuration:", e)