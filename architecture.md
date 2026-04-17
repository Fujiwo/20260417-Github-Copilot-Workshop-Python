# Pomodoro Timer Webアプリケーション アーキテクチャ案

## 目的

このドキュメントは、Flask と HTML/CSS/JavaScript を用いて実装するポモドーロタイマー Web アプリのアーキテクチャ案を整理したものです。

設計方針は次の 3 点です。

- UI モックに忠実な 1 画面アプリとして、まず小さく成立させる
- 将来的な機能追加に耐えられるよう、責務を分離する
- ユニットテストを書きやすい構造を最初から採用する

## 全体方針

最初の実装では、Flask は画面配信とデータ保存 API に責務を絞り、タイマーの進行そのものはブラウザ側で管理します。

この構成を採用する理由は次の通りです。

- 1 ユーザー向けの単純なタイマーでは、サーバー側で常時カウントダウンを保持する必要がない
- ボタン制御、残り時間表示、円形プログレス更新はフロントエンド側の責務として完結させた方が自然
- サーバー側は「今日の完了数」や「累計集中時間」など、永続化が必要な情報だけ扱えばよい

## 推奨ディレクトリ構成

ポモドーロ関連の実装は 1.pomodoro 配下に配置します。

```text
.
├── architecture.md
└── 1.pomodoro/
    ├── app.py
    ├── pomodoro/
    │   ├── __init__.py
    │   ├── routes/
    │   │   ├── web.py
    │   │   └── api.py
    │   ├── services/
    │   │   ├── session_service.py
    │   │   └── stats_service.py
    │   ├── repositories/
    │   │   ├── session_repository.py
    │   │   └── sqlite_session_repository.py
    │   ├── models/
    │   │   ├── session.py
    │   │   └── settings.py
    │   ├── templates/
    │   │   └── index.html
    │   └── static/
    │       ├── css/
    │       │   └── style.css
    │       └── js/
    │           ├── timer-core.js
    │           ├── timer-runner.js
    │           ├── ui.js
    │           ├── api.js
    │           └── storage.js
    ├── data/
    │   └── pomodoro.db
    └── tests/
        ├── backend/
        │   ├── test_api_sessions.py
        │   ├── test_session_service.py
        │   └── test_stats_service.py
        └── frontend/
            └── timer-core.test.js
```

## レイヤ構成

### 1. Flask アプリ層

Flask は app factory パターンで構成します。

- app.py: アプリ起動専用
- pomodoro/__init__.py: create_app を定義し、Blueprint や設定を組み立てる
- routes/web.py: HTML を返すエンドポイント
- routes/api.py: JSON API を返すエンドポイント

この構成にすることで、テスト時に設定やデータベース接続先を差し替えやすくなります。

### 2. Service 層

ビジネスロジックは service 層へ分離します。

- SessionService: セッション完了時の保存処理を担当
- StatsService: 今日の完了数や集中時間の集計を担当

Flask の route から直接 SQL を実行しないようにし、HTTP と業務ロジックを分離します。

### 3. Repository 層

永続化処理は repository 層で吸収します。

- session_repository.py: 永続化インターフェース相当
- sqlite_session_repository.py: SQLite 実装

これにより、テストでは in-memory 実装やモックに差し替えやすくなります。

### 4. Frontend 層

フロントエンドは見た目と状態管理を分離します。

- timer-core.js: タイマー状態遷移と残り時間計算を担う純粋ロジック
- timer-runner.js: setInterval などの実行制御を担当
- ui.js: DOM 更新のみを担当
- api.js: Flask API との通信を担当
- storage.js: LocalStorage を使う場合のアダプタ

この分離により、タイマーロジックの単体テストを DOM 非依存で実施できます。

## 画面設計

UI モックに基づく主要ブロックは次の 4 つです。

1. ヘッダー
2. タイマー表示領域
3. 操作ボタン領域
4. 今日の進捗サマリー領域

画面は 1 ページ構成とし、Flask は初回表示時に HTML を返し、その後の動的更新は JavaScript が担当します。

円形プログレスは SVG の circle 要素を利用し、stroke-dasharray と stroke-dashoffset で進捗を制御する想定です。CSS だけで再現するよりも、保守性と制御性が高くなります。

## フロントエンド状態管理

フロントエンドでは、少なくとも次の状態を明示的に持ちます。

```js
{
  mode: "work",           // work | shortBreak | longBreak
  status: "idle",         // idle | running | paused
  totalSeconds: 1500,
  remainingSeconds: 1500,
  completedPomodoros: 0,
  focusedSecondsToday: 0
}
```

状態遷移は明文化して管理します。

- idle -> running: 開始
- running -> paused: 一時停止
- paused -> running: 再開
- running -> idle: リセット
- running -> completed: 0 秒到達
- completed -> next mode or idle: 次モードへ遷移、または待機

状態遷移を明示しておくことで、ボタン制御とテストケースが整理しやすくなります。

## API 設計

初期段階では、API は最小限で十分です。

### Web

- GET /: メイン画面を返す

### API

- GET /api/stats/today: 今日の進捗を返す
- POST /api/sessions: 作業セッション完了を保存する
- GET /api/settings: 現在設定を返す
- POST /api/settings: 設定を更新する

レスポンス形式は早い段階で固定し、フロントエンドとの契約を明確にします。

例:

```json
{
  "completedPomodoros": 4,
  "focusedSecondsToday": 6000
}
```

## データ設計

永続化には SQLite を利用します。初期段階では次の 2 テーブルで十分です。

### sessions

- id
- session_type
- planned_seconds
- actual_seconds
- completed_at

### settings

- id
- work_minutes
- short_break_minutes
- long_break_minutes
- long_break_interval

セッション完了ごとに 1 レコードを保存し、今日の完了数や集中時間は completed_at を基準に集計します。

## テストしやすさを考慮した追加設計

### 1. app factory を採用する

Flask アプリを create_app で組み立てることで、テスト環境用設定を注入しやすくします。

### 2. route からロジックを排除する

route では入力検証とレスポンス整形のみを行い、業務ロジックは service 層に集約します。

### 3. repository で DB 依存を隔離する

DB アクセスを abstraction の背後に置くことで、ユニットテストでは DB 不要の軽量テストを書けます。

### 4. JavaScript の pure logic を分離する

timer-core.js は DOM や setInterval に依存しない純粋関数または純粋クラスとして実装します。

### 5. Clock abstraction を導入する

Date.now や setInterval に直接依存せず、現在時刻取得や tick 実行を差し替え可能にします。これにより時間依存テストが安定します。

### 6. formatter を独立させる

「25:00」や「1時間40分」のような表示文字列変換は独立した関数に切り出します。表示ロジックを pure function にすることでテストが容易になります。

### 7. storage adapter を用意する

LocalStorage を使う場合でも storage.js を介してアクセスし、テスト時にモック可能な構造にします。

## 推奨テスト戦略

### バックエンド

- pytest で service 層の単体テストを書く
- Flask test client で API テストを書く
- repository 層は必要に応じて SQLite の統合テストを行う

### フロントエンド

- timer-core.js を Vitest または Jest で単体テストする
- formatter や状態遷移関数を重点的にテストする
- ui.js は必要最小限のみ DOM テストを行う

### E2E

最低限の操作フローだけを Playwright などで確認します。

- 開始
- 完了
- リセット
- 今日の進捗反映

## 実装順序

段階的に進める前提で、実装順は次の通りとします。

1. Flask でメイン画面を返す最小構成を作る
2. HTML/CSS で UI モックを再現する
3. timer-core.js と ui.js でタイマーの基本動作を作る
4. API と SQLite を追加して進捗を永続化する
5. 設定変更、休憩モード、自動遷移、通知などを追加する

この順序により、まず UI と操作感を固め、その後に永続化と拡張機能を安全に積み上げられます。

## まとめ

このアプリでは、Flask を薄く保ち、フロントエンドのタイマーロジックとサーバー側の保存・集計ロジックを明確に分離する構成が適しています。

特に、ユニットテストのしやすさを重視する場合は次の方針が重要です。

- Flask は app factory + route/service/repository 分離
- JavaScript は timer core と UI 更新を分離
- 時間依存やストレージ依存は差し替え可能な形にする

この構成であれば、まずはシンプルな 1 画面アプリとして素早く立ち上げつつ、将来的な設定機能、履歴機能、通知機能、PWA 化などにも拡張しやすくなります。