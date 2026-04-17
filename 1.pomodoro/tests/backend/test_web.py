def test_index_returns_ok(client):
    response = client.get("/")

    assert response.status_code == 200


def test_index_renders_expected_timer_shell(client):
    response = client.get("/")
    html = response.get_data(as_text=True)

    assert "ポモドーロタイマー" in response.get_data(as_text=True)
    assert "Flask の土台構築が完了しました" in html
    assert "25:00" in html
    assert "開始" in html
    assert "リセット" in html
    assert "今日の進捗" in html


def test_index_links_stylesheet(client):
    response = client.get("/")
    html = response.get_data(as_text=True)

    assert "/static/css/style.css" in html


def test_stylesheet_is_served(client):
    response = client.get("/static/css/style.css")
    css = response.get_data(as_text=True)

    assert response.status_code == 200
    assert ".timer-card" in css
    assert "linear-gradient" in css
