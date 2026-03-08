"""
LINE Bot メインアプリケーション

Flask ベースの Webhook サーバー。
LINE プラットフォームからのイベントを受信し、署名を検証してハンドラに渡す。
"""

import sys
import os

# プロジェクトルートをパスに追加
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Flask, request, abort
from linebot.v3 import WebhookHandler
from linebot.v3.exceptions import InvalidSignatureError
from linebot.v3.messaging import Configuration, ApiClient, MessagingApi
from linebot.v3.webhooks import (
    MessageEvent,
    PostbackEvent,
    TextMessageContent,
    ImageMessageContent,
)

import config
from bot.handlers import handle_text, handle_image, handle_postback

# 環境変数の検証
config.validate()

app = Flask(__name__)

# LINE Bot SDK v3 の初期化
configuration = Configuration(access_token=config.LINE_CHANNEL_ACCESS_TOKEN)
handler = WebhookHandler(config.LINE_CHANNEL_SECRET)


@app.route("/callback", methods=["POST"])
def callback():
    """
    LINE Webhook エンドポイント

    LINE プラットフォームからの POST リクエストを受け取り、
    署名を検証してイベントハンドラに渡す。
    """
    # リクエストヘッダーから署名を取得
    signature = request.headers.get("X-Line-Signature", "")

    # リクエストボディを取得
    body = request.get_data(as_text=True)
    app.logger.info("Received webhook request")

    # 署名を検証してイベントを処理
    try:
        handler.handle(body, signature)
    except InvalidSignatureError:
        app.logger.error("Invalid signature")
        abort(400)

    return "OK"


@handler.add(MessageEvent, message=TextMessageContent)
def on_text_message(event):
    """テキストメッセージを受信したときの処理"""
    with ApiClient(configuration) as api_client:
        api = MessagingApi(api_client)
        handle_text(api, event)


@handler.add(MessageEvent, message=ImageMessageContent)
def on_image_message(event):
    """画像メッセージを受信したときの処理"""
    with ApiClient(configuration) as api_client:
        api = MessagingApi(api_client)
        handle_image(api, event)


@handler.add(PostbackEvent)
def on_postback(event):
    """ポストバックイベントを受信したときの処理"""
    with ApiClient(configuration) as api_client:
        api = MessagingApi(api_client)
        handle_postback(api, event)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=config.PORT, debug=True)
