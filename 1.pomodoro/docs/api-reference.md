# API リファレンス

## 概要

現時点で実装されているエンドポイントは Web ルート（HTML 配信）のみです。REST API エンドポイントは未実装です。

---

## Web エンドポイント

### `GET /`

メイン画面を返します。

**Blueprint:** `web` (`pomodoro/routes/web.py`)

**レスポンス**

| 項目 | 値 |
|------|----|
| ステータスコード | `200 OK` |
| Content-Type | `text/html; charset=utf-8` |
| ボディ | `templates/index.html` をレンダリングした HTML |

**レスポンス例（抜粋）**

```html
<!DOCTYPE html>
<html lang="ja">
  ...
  <title>ポモドーロタイマー</title>
  ...
</html>
```

---

## 未実装の予定エンドポイント

以下のエンドポイントはアーキテクチャ設計書に記載されていますが、現時点では実装されていません。

| メソッド | パス | 概要 |
|----------|------|------|
| `GET` | `/api/stats/today` | 今日の進捗を返す |
| `POST` | `/api/sessions` | 作業セッション完了を保存する |
| `GET` | `/api/settings` | 現在設定を返す |
| `POST` | `/api/settings` | 設定を更新する |
