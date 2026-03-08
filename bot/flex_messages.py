"""
Flex Message テンプレート集

実用的な Flex Message を関数で生成する。
業務に合わせてテンプレートを追加・カスタマイズできる。

参考: https://developers.line.biz/ja/docs/messaging-api/using-flex-messages/
"""

from linebot.v3.messaging import FlexMessage, FlexContainer


def build_sales_report(
    date: str,
    total_sales: int,
    order_count: int,
    top_item: str,
) -> FlexMessage:
    """
    売上レポート通知カード

    日次・月次の売上サマリーをカード形式で通知する。

    Args:
        date: レポート日付（例: "2024-01-15"）
        total_sales: 合計売上金額
        order_count: 注文件数
        top_item: 売上トップ商品名
    """
    container = {
        "type": "bubble",
        "header": {
            "type": "box",
            "layout": "vertical",
            "contents": [
                {
                    "type": "text",
                    "text": "売上レポート",
                    "weight": "bold",
                    "size": "lg",
                    "color": "#1DB446",
                },
                {
                    "type": "text",
                    "text": date,
                    "size": "sm",
                    "color": "#aaaaaa",
                },
            ],
            "backgroundColor": "#f7f7f7",
            "paddingAll": "20px",
        },
        "body": {
            "type": "box",
            "layout": "vertical",
            "contents": [
                {
                    "type": "text",
                    "text": f"¥{total_sales:,}",
                    "weight": "bold",
                    "size": "xxl",
                    "margin": "md",
                },
                {
                    "type": "text",
                    "text": "合計売上",
                    "size": "xs",
                    "color": "#aaaaaa",
                },
                {"type": "separator", "margin": "lg"},
                {
                    "type": "box",
                    "layout": "vertical",
                    "margin": "lg",
                    "contents": [
                        {
                            "type": "box",
                            "layout": "horizontal",
                            "contents": [
                                {
                                    "type": "text",
                                    "text": "注文件数",
                                    "size": "sm",
                                    "color": "#555555",
                                    "flex": 0,
                                },
                                {
                                    "type": "text",
                                    "text": f"{order_count} 件",
                                    "size": "sm",
                                    "color": "#111111",
                                    "align": "end",
                                },
                            ],
                        },
                        {
                            "type": "box",
                            "layout": "horizontal",
                            "margin": "md",
                            "contents": [
                                {
                                    "type": "text",
                                    "text": "トップ商品",
                                    "size": "sm",
                                    "color": "#555555",
                                    "flex": 0,
                                },
                                {
                                    "type": "text",
                                    "text": top_item,
                                    "size": "sm",
                                    "color": "#111111",
                                    "align": "end",
                                },
                            ],
                        },
                    ],
                },
            ],
            "paddingAll": "20px",
        },
    }

    return FlexMessage(
        alt_text=f"売上レポート ({date}): ¥{total_sales:,}",
        contents=FlexContainer.from_dict(container),
    )


def build_booking_confirmation(
    name: str,
    date: str,
    time: str,
    service: str,
) -> FlexMessage:
    """
    予約確認カード

    予約内容を確認するカード。操作ボタン付き。

    Args:
        name: 予約者名
        date: 予約日（例: "2024-01-20"）
        time: 予約時刻（例: "14:00"）
        service: サービス名
    """
    container = {
        "type": "bubble",
        "header": {
            "type": "box",
            "layout": "vertical",
            "contents": [
                {
                    "type": "text",
                    "text": "予約確認",
                    "weight": "bold",
                    "size": "lg",
                    "color": "#ffffff",
                }
            ],
            "backgroundColor": "#0367D3",
            "paddingAll": "20px",
        },
        "body": {
            "type": "box",
            "layout": "vertical",
            "contents": [
                _info_row("予約者", name),
                _info_row("日付", date),
                _info_row("時刻", time),
                _info_row("サービス", service),
            ],
            "paddingAll": "20px",
            "spacing": "md",
        },
        "footer": {
            "type": "box",
            "layout": "horizontal",
            "contents": [
                {
                    "type": "button",
                    "action": {
                        "type": "postback",
                        "label": "確定",
                        "data": f"action=confirm&name={name}",
                    },
                    "style": "primary",
                    "color": "#0367D3",
                },
                {
                    "type": "button",
                    "action": {
                        "type": "postback",
                        "label": "変更",
                        "data": f"action=modify&name={name}",
                    },
                    "style": "secondary",
                    "margin": "md",
                },
            ],
            "paddingAll": "15px",
        },
    }

    return FlexMessage(
        alt_text=f"予約確認: {name}様 {date} {time}",
        contents=FlexContainer.from_dict(container),
    )


def build_confirm_dialog(
    title: str,
    body: str,
    confirm_data: str,
    cancel_data: str,
    confirm_label: str = "はい",
    cancel_label: str = "いいえ",
) -> FlexMessage:
    """
    確認ダイアログ

    はい/いいえ の選択肢付き確認メッセージ。

    Args:
        title: ダイアログのタイトル
        body: 本文（説明テキスト）
        confirm_data: 「はい」ボタンのポストバックデータ
        cancel_data: 「いいえ」ボタンのポストバックデータ
        confirm_label: 確定ボタンのラベル（デフォルト: "はい"）
        cancel_label: キャンセルボタンのラベル（デフォルト: "いいえ"）
    """
    container = {
        "type": "bubble",
        "body": {
            "type": "box",
            "layout": "vertical",
            "contents": [
                {
                    "type": "text",
                    "text": title,
                    "weight": "bold",
                    "size": "lg",
                },
                {
                    "type": "text",
                    "text": body,
                    "size": "sm",
                    "color": "#666666",
                    "margin": "md",
                    "wrap": True,
                },
            ],
            "paddingAll": "20px",
        },
        "footer": {
            "type": "box",
            "layout": "horizontal",
            "contents": [
                {
                    "type": "button",
                    "action": {
                        "type": "postback",
                        "label": confirm_label,
                        "data": confirm_data,
                    },
                    "style": "primary",
                    "color": "#E24F4F",
                },
                {
                    "type": "button",
                    "action": {
                        "type": "postback",
                        "label": cancel_label,
                        "data": cancel_data,
                    },
                    "style": "secondary",
                    "margin": "md",
                },
            ],
            "paddingAll": "15px",
        },
    }

    return FlexMessage(
        alt_text=title,
        contents=FlexContainer.from_dict(container),
    )


def _info_row(label: str, value: str) -> dict:
    """情報行（ラベル: 値）のコンポーネントを生成する"""
    return {
        "type": "box",
        "layout": "horizontal",
        "contents": [
            {
                "type": "text",
                "text": label,
                "size": "sm",
                "color": "#aaaaaa",
                "flex": 2,
            },
            {
                "type": "text",
                "text": value,
                "size": "sm",
                "color": "#333333",
                "flex": 4,
                "wrap": True,
            },
        ],
    }
