"""
プッシュ通知送信ユーティリティ

特定ユーザーへの通知送信や一斉配信を行う。
定期通知パターン（日次レポート、リマインダー等）のサンプルを含む。
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from linebot.v3.messaging import (
    Configuration,
    ApiClient,
    MessagingApi,
    PushMessageRequest,
    BroadcastRequest,
    TextMessage,
)

import config
from bot.flex_messages import build_sales_report


def push_text(user_id: str, text: str):
    """
    特定ユーザーにテキストメッセージを送信する

    Args:
        user_id: 送信先のユーザー ID
        text: 送信するテキスト
    """
    config.validate()
    configuration = Configuration(access_token=config.LINE_CHANNEL_ACCESS_TOKEN)

    with ApiClient(configuration) as api_client:
        api = MessagingApi(api_client)
        api.push_message(
            PushMessageRequest(
                to=user_id,
                messages=[TextMessage(text=text)],
            )
        )
    print(f"テキストを送信しました: {user_id}")


def push_sales_report(user_id: str, date: str, total_sales: int, order_count: int, top_item: str):
    """
    売上レポートを Flex Message で送信する

    Args:
        user_id: 送信先のユーザー ID
        date: レポート日付
        total_sales: 合計売上
        order_count: 注文件数
        top_item: 売上トップ商品
    """
    config.validate()
    configuration = Configuration(access_token=config.LINE_CHANNEL_ACCESS_TOKEN)

    flex = build_sales_report(date, total_sales, order_count, top_item)

    with ApiClient(configuration) as api_client:
        api = MessagingApi(api_client)
        api.push_message(
            PushMessageRequest(
                to=user_id,
                messages=[flex],
            )
        )
    print(f"売上レポートを送信しました: {user_id}")


def broadcast_text(text: str):
    """
    全友だちにテキストメッセージを一斉配信する

    注意: 配信数はメッセージ通数にカウントされます。

    Args:
        text: 送信するテキスト
    """
    config.validate()
    configuration = Configuration(access_token=config.LINE_CHANNEL_ACCESS_TOKEN)

    with ApiClient(configuration) as api_client:
        api = MessagingApi(api_client)
        api.broadcast(
            BroadcastRequest(
                messages=[TextMessage(text=text)],
            )
        )
    print("一斉配信を送信しました")


# --- 定期通知パターンのサンプル ---
#
# cron や スケジューラと組み合わせて使う:
#
# 例: 毎朝9時に日次レポートを送信
#   crontab -e
#   0 9 * * * cd /path/to/project && python -m bot.notifier daily USER_ID
#
# 例: Python スケジューラ（schedule ライブラリ）
#   import schedule
#   schedule.every().day.at("09:00").do(push_text, user_id, "おはようございます")


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="通知の送信")
    subparsers = parser.add_subparsers(dest="command")

    # テキスト通知
    text_parser = subparsers.add_parser("text", help="テキスト通知を送信")
    text_parser.add_argument("user_id", help="送信先ユーザー ID")
    text_parser.add_argument("message", help="送信するメッセージ")

    # 売上レポート通知
    report_parser = subparsers.add_parser("daily", help="日次売上レポートを送信")
    report_parser.add_argument("user_id", help="送信先ユーザー ID")

    # 一斉配信
    broadcast_parser = subparsers.add_parser("broadcast", help="全友だちに一斉配信")
    broadcast_parser.add_argument("message", help="送信するメッセージ")

    args = parser.parse_args()

    if args.command == "text":
        push_text(args.user_id, args.message)
    elif args.command == "daily":
        # サンプルデータで送信（実際はDB等から取得する）
        push_sales_report(
            user_id=args.user_id,
            date="2024-01-15",
            total_sales=128000,
            order_count=15,
            top_item="LINE Bot 開発",
        )
    elif args.command == "broadcast":
        broadcast_text(args.message)
    else:
        parser.print_help()
