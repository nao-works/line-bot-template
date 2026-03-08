"""
設定モジュール — 環境変数からLINE Bot の設定を読み込む
"""

import os
from dotenv import load_dotenv

# .env ファイルがあれば読み込む
load_dotenv()


# LINE Messaging API の認証情報
LINE_CHANNEL_SECRET = os.environ.get("LINE_CHANNEL_SECRET", "")
LINE_CHANNEL_ACCESS_TOKEN = os.environ.get("LINE_CHANNEL_ACCESS_TOKEN", "")

# サーバー設定
PORT = int(os.environ.get("PORT", 8080))


def validate():
    """必須の環境変数が設定されているか確認する"""
    missing = []
    if not LINE_CHANNEL_SECRET:
        missing.append("LINE_CHANNEL_SECRET")
    if not LINE_CHANNEL_ACCESS_TOKEN:
        missing.append("LINE_CHANNEL_ACCESS_TOKEN")

    if missing:
        raise EnvironmentError(
            f"必須の環境変数が未設定です: {', '.join(missing)}\n"
            ".env.example を参考に .env ファイルを作成してください。"
        )
