from pomodoro import create_app


def test_create_app_uses_default_config():
    app = create_app()

    assert app.config["SECRET_KEY"] == "dev"
    assert app.config["TESTING"] is False


def test_create_app_applies_test_config_overrides():
    app = create_app({"TESTING": True, "SECRET_KEY": "test-secret"})

    assert app.config["TESTING"] is True
    assert app.config["SECRET_KEY"] == "test-secret"


def test_create_app_registers_web_blueprint_route():
    app = create_app({"TESTING": True})

    rules = {rule.rule: rule.endpoint for rule in app.url_map.iter_rules()}

    assert "/" in rules
    assert rules["/"] == "web.index"