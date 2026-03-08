# LINE Bot テンプレート

LINE Messaging API を使った Bot 開発のテンプレートです。
Webhook 受信からリッチメニュー、Flex Message、プッシュ通知まで、実用的な機能を一通り揃えています。

## 機能一覧

- **Webhook 受信** — LINE プラットフォームからのイベントを受信・署名検証
- **テキスト応答** — ユーザーのメッセージに自動応答
- **リッチメニュー** — Pillow で画像生成 + API でメニュー登録
- **Flex Message** — 売上レポート、予約確認カードなど実用テンプレート
- **プッシュ通知** — 定期通知・一斉配信ユーティリティ

## 構成

```
line-bot-template/
├── bot/
│   ├── app.py              # Flask メインアプリ（Webhook エンドポイント）
│   ├── handlers.py         # メッセージハンドラ（テキスト・画像・ポストバック）
│   ├── flex_messages.py    # Flex Message テンプレート集
│   ├── rich_menu.py        # リッチメニュー作成・設定
│   └── notifier.py         # プッシュ通知ユーティリティ
├── config.py               # 環境変数の読み込み
├── requirements.txt
├── .env.example
└── .gitignore
```

## アーキテクチャ

```
┌──────────┐    Webhook     ┌──────────────┐    Reply     ┌──────────┐
│   LINE   │ ─────────────> │  Flask App   │ ──────────> │   LINE   │
│  Platform│ <───────────── │  (app.py)    │             │  Platform│
└──────────┘   Response     │              │             └──────────┘
                            │  handlers.py │
                            │  flex_messages.py
                            │  rich_menu.py│
                            └──────┬───────┘
                                   │ Push
                            ┌──────▼───────┐
                            │ notifier.py  │ ── 定期通知・一斉配信
                            └──────────────┘
```

## セットアップ

### 1. LINE Developers Console

1. [LINE Developers](https://developers.line.biz/) でプロバイダーを作成
2. **Messaging API チャネル** を新規作成
3. チャネル設定から以下を取得:
   - **チャネルシークレット** （Basic settings）
   - **チャネルアクセストークン（長期）** （Messaging API settings で発行）

### 2. 環境構築

```bash
# リポジトリをクローン
git clone https://github.com/nao-works/line-bot-template.git
cd line-bot-template

# 仮想環境を作成
python3 -m venv venv
source venv/bin/activate

# 依存パッケージをインストール
pip install -r requirements.txt

# 環境変数を設定
cp .env.example .env
# .env を編集してトークンを入力
```

### 3. Webhook URL の設定

LINE Developers Console > Messaging API settings > Webhook URL に、Bot のエンドポイントを登録します。

```
https://your-domain.com/callback
```

## デプロイ

### ローカル開発（ngrok）

```bash
# Bot を起動
python -m bot.app

# 別ターミナルで ngrok を起動
ngrok http 8080

# 表示された https://xxxx.ngrok.io/callback を Webhook URL に設定
```

### 本番デプロイ

以下のプラットフォームに対応しやすい構成です:

- **Cloudflare Workers** — エッジで低レイテンシ（要アダプター）
- **Railway / Render** — Flask アプリをそのままデプロイ
- **AWS Lambda** — Mangum 等で ASGI/WSGI アダプター経由
- **VPS (systemd)** — gunicorn + nginx で運用

## カスタマイズのポイント

| ファイル | 変更内容 |
|---------|---------|
| `bot/handlers.py` | 応答ロジックの追加・変更 |
| `bot/flex_messages.py` | 業務に合わせた Flex Message テンプレート |
| `bot/rich_menu.py` | メニューのレイアウト・アクション |
| `bot/notifier.py` | 通知のスケジュール・送信先 |

## Flex Message サンプル

このテンプレートには以下の Flex Message が含まれています:

- **売上レポート通知** — 日次/月次の売上サマリーをカード形式で通知
- **予約確認カード** — 予約内容の確認と操作ボタン付き
- **確認ダイアログ** — はい/いいえの選択肢付き確認メッセージ

---

## 開発者

**colife** — LINE Bot・業務自動化の開発を行っています。

ココナラ・ランサーズにて LINE Bot 開発のご依頼を承っています。
通知 Bot、予約管理 Bot、業務連携 Bot など、お気軽にご相談ください。

## ライセンス

MIT
