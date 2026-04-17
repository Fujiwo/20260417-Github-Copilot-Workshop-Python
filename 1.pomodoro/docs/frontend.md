# フロントエンドドキュメント

## 現在の実装状況

現時点では、フロントエンドは静的な HTML テンプレートと CSS スタイルシートのみで構成されています。JavaScript は未実装です。

---

## ファイル構成

```text
pomodoro/
├── templates/
│   └── index.html          # メイン画面テンプレート
└── static/
    └── css/
        └── style.css       # スタイルシート
```

---

## テンプレート

### `templates/index.html`

Flask の `render_template` によって配信されるメイン画面です。

**主要な HTML ブロック**

| セクション | クラス名 | 概要 |
|-----------|---------|------|
| 全体ラッパー | `.app-shell` | 画面全体を囲むコンテナ |
| タイマーカード | `.timer-card` | タイマー UI をまとめたカード |
| ヘッダー | `.timer-card__header` | タイトル（ポモドーロタイマー）とサブタイトルを表示 |
| タイマー表示 | `.timer-panel` | 現在のモード名と残り時間を表示 |
| 操作ボタン | `.controls` | 「開始」「リセット」ボタンを配置 |
| 進捗サマリー | `.summary-card` | 今日の完了回数と集中時間を表示 |

**現在の静的表示内容**

- モード表示: `作業中`（固定）
- 残り時間: `25:00`（固定）
- 今日の完了: `0`（固定）
- 今日の集中時間: `0分`（固定）

> ⚠️ 現在はすべての値が静的です。JavaScript によるタイマー制御は未実装です。

---

## スタイルシート

### `static/css/style.css`

**主要なスタイル**

| セレクタ | 説明 |
|---------|------|
| `:root` | フォント（Hiragino Sans / Noto Sans JP）、背景グラデーション（`#7168d8` → `#6558c9`）、文字色 `#2d2d3a` |
| `body` | `min-height: 100vh`、`display: grid`、`place-items: center` でコンテンツを中央配置 |
| `.timer-card` | 最大幅 `420px`、角丸 `24px`、背景色 `#f5f5fb`、ボックスシャドウ付きカード |
| `.timer-panel` | 白背景、角丸 `20px`、テキスト中央寄せ |
| `.timer-panel__display` | `clamp(3rem, 8vw, 4.5rem)` の大きなフォントサイズ、太字 |
| `.controls button` | 角丸ピル型、背景色 `#6f6ff2`（紫）、白テキスト |
| `.controls__secondary` | 透明背景、`#6f6ff2` のボーダーとテキスト（アウトラインボタン） |
| `.summary-card` | 背景色 `#e9e9fb`（薄紫）、2カラムグリッドで統計値を並べる |
| `@media (max-width: 520px)` | モバイル対応：カードのパディング縮小、ボタンを縦並びに変更 |

---

## 未実装のフロントエンドモジュール

以下のモジュールはアーキテクチャ設計書に記載されていますが、現時点では実装されていません。

| ファイル | 役割 |
|---------|------|
| `static/js/timer-core.js` | タイマー状態遷移と残り時間計算（pure logic） |
| `static/js/timer-runner.js` | `setInterval` などの実行制御 |
| `static/js/ui.js` | DOM 更新処理 |
| `static/js/api.js` | Flask API との HTTP 通信 |
| `static/js/storage.js` | LocalStorage アダプタ |
