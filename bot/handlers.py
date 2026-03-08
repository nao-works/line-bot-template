"""
メッセージハンドラ

テキスト応答、画像受信、ポストバック処理を担当する。
業務に合わせてここをカスタマイズする。
"""

from linebot.v3.messaging import (
    MessagingApi,
    ReplyMessageRequest,
    TextMessage,
)

from bot.flex_messages import (
    build_sales_report,
    build_booking_confirmation,
    build_confirm_dialog,
)


def handle_text(api: MessagingApi, event):
    """
    テキストメッセージの処理

    キーワードに応じて応答を切り替える。
    マッチしない場合はエコー応答を返す。
    """
    text = event.message.text.strip()
    reply_token = event.reply_token

    # キーワードに応じた応答
    if text == "売上":
        # Flex Message で売上レポートを送信
        flex = build_sales_report(
            date="2024-01-15",
            total_sales=128000,
            order_count=15,
            top_item="LINE Bot 開発",
        )
        api.reply_message(
            ReplyMessageRequest(
                reply_token=reply_token,
                messages=[flex],
            )
        )

    elif text == "予約確認":
        # Flex Message で予約確認カードを送信
        flex = build_booking_confirmation(
            name="山田太郎",
            date="2024-01-20",
            time="14:00",
            service="コンサルティング",
        )
        api.reply_message(
            ReplyMessageRequest(
                reply_token=reply_token,
                messages=[flex],
            )
        )

    elif text == "確認":
        # 確認ダイアログを送信
        flex = build_confirm_dialog(
            title="予約をキャンセルしますか？",
            body="1月20日 14:00 の予約をキャンセルします。",
            confirm_data="action=cancel&booking_id=12345",
            cancel_data="action=keep&booking_id=12345",
        )
        api.reply_message(
            ReplyMessageRequest(
                reply_token=reply_token,
                messages=[flex],
            )
        )

    elif text == "ヘルプ":
        help_text = (
            "使い方:\n"
            '・「売上」→ 売上レポートを表示\n'
            '・「予約確認」→ 予約確認カードを表示\n'
            '・「確認」→ 確認ダイアログを表示\n'
            '・「ヘルプ」→ この説明を表示'
        )
        api.reply_message(
            ReplyMessageRequest(
                reply_token=reply_token,
                messages=[TextMessage(text=help_text)],
            )
        )

    else:
        # デフォルト: エコー応答
        api.reply_message(
            ReplyMessageRequest(
                reply_token=reply_token,
                messages=[TextMessage(text=f"受信しました: {text}")],
            )
        )


def handle_image(api: MessagingApi, event):
    """
    画像メッセージの処理

    画像を受信したことを通知する。
    必要に応じて画像の保存や解析処理を追加する。
    """
    api.reply_message(
        ReplyMessageRequest(
            reply_token=event.reply_token,
            messages=[TextMessage(text="画像を受信しました。")],
        )
    )


def handle_postback(api: MessagingApi, event):
    """
    ポストバックイベントの処理

    リッチメニューや Flex Message のボタンからのアクションを処理する。
    data パラメータを解析して適切な処理を行う。
    """
    data = event.postback.data

    # クエリ文字列形式のデータを解析
    params = dict(param.split("=") for param in data.split("&") if "=" in param)
    action = params.get("action", "")

    if action == "cancel":
        booking_id = params.get("booking_id", "不明")
        api.reply_message(
            ReplyMessageRequest(
                reply_token=event.reply_token,
                messages=[TextMessage(text=f"予約 #{booking_id} をキャンセルしました。")],
            )
        )

    elif action == "keep":
        api.reply_message(
            ReplyMessageRequest(
                reply_token=event.reply_token,
                messages=[TextMessage(text="予約を維持します。")],
            )
        )

    else:
        api.reply_message(
            ReplyMessageRequest(
                reply_token=event.reply_token,
                messages=[TextMessage(text=f"アクションを受信: {data}")],
            )
        )
