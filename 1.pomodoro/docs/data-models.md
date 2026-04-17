# データモデル仕様

## 現在の実装状況

現時点では、データモデルは実装されていません。Flask の土台（画面表示のみ）が実装済みの段階であり、SQLite データベースや ORM/モデルクラスは存在しません。

---

## 予定されているデータモデル

以下はアーキテクチャ設計書に記載されている予定のモデルです。実装後に本ドキュメントを更新してください。

### sessions テーブル

作業セッションの記録を保存します。

| カラム名 | 型 | 説明 |
|---------|-----|------|
| `id` | INTEGER | 主キー |
| `session_type` | TEXT | セッション種別（例: `work`, `short_break`, `long_break`） |
| `planned_seconds` | INTEGER | 予定秒数 |
| `actual_seconds` | INTEGER | 実際の経過秒数 |
| `completed_at` | DATETIME | 完了日時 |

### settings テーブル

ユーザー設定を保存します。

| カラム名 | 型 | 説明 |
|---------|-----|------|
| `id` | INTEGER | 主キー |
| `work_minutes` | INTEGER | 作業時間（分） |
| `short_break_minutes` | INTEGER | 短い休憩時間（分） |
| `long_break_minutes` | INTEGER | 長い休憩時間（分） |
| `long_break_interval` | INTEGER | 長い休憩に入るまでの作業完了回数 |

---

## 実装予定のファイル

| ファイル | 役割 |
|---------|------|
| `pomodoro/models/session.py` | セッションモデル定義 |
| `pomodoro/models/settings.py` | 設定モデル定義 |
| `pomodoro/repositories/session_repository.py` | リポジトリインターフェース |
| `pomodoro/repositories/sqlite_session_repository.py` | SQLite 実装 |
