# アーキテクチャ概要

## 現在の実装状況

現時点では、Flask アプリの最小構成（土台）が実装されています。実装済みのコンポーネントのみをドキュメントします。

---

## ディレクトリ構成（現在）

```text
1.pomodoro/
├── app.py                        # アプリ起動エントリーポイント
├── requirements.txt              # 依存パッケージ
├── pomodoro/
│   ├── __init__.py               # app factory (create_app)
│   ├── routes/
│   │   ├── __init__.py
│   │   └── web.py                # Web ルート Blueprint
│   ├── templates/
│   │   └── index.html            # メイン画面テンプレート
│   └── static/
│       └── css/
│           └── style.css         # スタイルシート
└── tests/
    ├── conftest.py               # pytest フィクスチャ
    └── backend/
        ├── test_app_factory.py   # app factory のテスト
        └── test_web.py           # Web ルートのテスト
```

---

## レイヤ構成

### Flask アプリ層

Flask は **app factory パターン** で構成されています。

#### `app.py`

アプリ起動専用のエントリーポイントです。`create_app()` を呼び出して Flask インスタンスを取得し、起動します。

```python
from pomodoro import create_app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
```

#### `pomodoro/__init__.py` — `create_app`

Flask アプリを組み立てる factory 関数です。テスト時に設定を上書きできます。

```python
def create_app(test_config=None):
    app = Flask(__name__)
    app.config.from_mapping(
        SECRET_KEY="dev",
        TESTING=False,
    )
    if test_config:
        app.config.update(test_config)
    app.register_blueprint(web_bp)
    return app
```

**デフォルト設定**

| キー | 値 |
|------|-----|
| `SECRET_KEY` | `"dev"` |
| `TESTING` | `False` |

#### `pomodoro/routes/web.py` — `web_bp`

HTML を返す Blueprint です。

| エンドポイント | Blueprint 名 | エンドポイント名 |
|---------------|-------------|----------------|
| `GET /` | `web` | `web.index` |

---

## 未実装のレイヤ

以下のレイヤはアーキテクチャ設計書に記載されていますが、現時点では実装されていません。

- **Service 層** (`services/`) — ビジネスロジック
- **Repository 層** (`repositories/`) — SQLite 永続化
- **Model 層** (`models/`) — データモデル
- **API ルート** (`routes/api.py`) — REST API エンドポイント
- **フロントエンド JS** (`static/js/`) — タイマーロジック

---

## テスト構成

pytest を使用します。`tests/conftest.py` で `app` および `client` フィクスチャを定義しています。

```python
@pytest.fixture
def app():
    return create_app({"TESTING": True})

@pytest.fixture
def client(app):
    return app.test_client()
```

テストファイル一覧:

| ファイル | 内容 |
|---------|------|
| `tests/backend/test_app_factory.py` | `create_app` の設定・Blueprint 登録を検証 |
| `tests/backend/test_web.py` | `GET /` のレスポンス、HTML 内容、スタイルシート配信を検証 |
