from api import create_app


class DevConfig:
    DEBUG = True


class TestConfig:
    DEBUG = False


app1 = create_app(DevConfig)
app2 = create_app(TestConfig)

print("App 1 Debug:", app1.config["DEBUG"])
print("App 2 Debug:", app2.config["DEBUG"])
print("Independent apps:", app1 is not app2)

# Reflection:
# Independent apps allow testing with separate configurations
# without affecting the development application.

# Actual output:
# App 1 Debug: True
# App 2 Debug: False
# Independent apps: True