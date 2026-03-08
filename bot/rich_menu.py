"""
リッチメニュー作成・設定スクリプト

Pillow でメニュー画像を生成し、LINE API でリッチメニューを登録する。
スタンドアロンで実行可能: python -m bot.rich_menu
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from PIL import Image, ImageDraw, ImageFont
from linebot.v3.messaging import (
    Configuration,
    ApiClient,
    MessagingApi,
    MessagingApiBlob,
    RichMenuRequest,
    RichMenuSize,
    RichMenuArea,
    RichMenuBounds,
    PostbackAction,
    URIAction,
    MessageAction,
)

import config


# リッチメニューのレイアウト定義
# 2行 x 3列 の6分割メニュー（2500 x 1686 px）
MENU_WIDTH = 2500
MENU_HEIGHT = 1686
COLS = 3
ROWS = 2
CELL_W = MENU_WIDTH // COLS
CELL_H = MENU_HEIGHT // ROWS

# 各セルのラベルとアクション
MENU_ITEMS = [
    {"label": "売上確認", "action": MessageAction(text="売上")},
    {"label": "予約一覧", "action": MessageAction(text="予約確認")},
    {"label": "ヘルプ", "action": MessageAction(text="ヘルプ")},
    {"label": "設定", "action": PostbackAction(label="設定", data="action=settings")},
    {"label": "お知らせ", "action": URIAction(label="お知らせ", uri="https://example.com/news")},
    {"label": "お問合せ", "action": URIAction(label="お問合せ", uri="https://example.com/contact")},
]

# メニュー画像の配色
BG_COLOR = "#2C3E50"
CELL_COLORS = ["#3498DB", "#2ECC71", "#E74C3C", "#9B59B6", "#F39C12", "#1ABC9C"]
TEXT_COLOR = "#FFFFFF"


def generate_menu_image(output_path: str = "rich_menu_image.png"):
    """
    リッチメニュー画像を生成する

    Pillow で 2500x1686 の画像を作成し、6分割のセルにラベルを描画する。
    フォントが見つからない場合はデフォルトフォントを使用する。
    """
    img = Image.new("RGB", (MENU_WIDTH, MENU_HEIGHT), BG_COLOR)
    draw = ImageDraw.Draw(img)

    # フォントの読み込み（環境に応じてフォールバック）
    font = None
    font_paths = [
        "/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc",
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for fp in font_paths:
        if os.path.exists(fp):
            try:
                font = ImageFont.truetype(fp, 48)
                break
            except (OSError, IOError):
                continue

    if font is None:
        font = ImageFont.load_default()

    # 各セルを描画
    for i, item in enumerate(MENU_ITEMS):
        col = i % COLS
        row = i // COLS
        x = col * CELL_W
        y = row * CELL_H

        # セル背景
        draw.rectangle(
            [x + 4, y + 4, x + CELL_W - 4, y + CELL_H - 4],
            fill=CELL_COLORS[i],
        )

        # ラベルテキスト（中央配置）
        bbox = draw.textbbox((0, 0), item["label"], font=font)
        tw = bbox[2] - bbox[0]
        th = bbox[3] - bbox[1]
        tx = x + (CELL_W - tw) // 2
        ty = y + (CELL_H - th) // 2
        draw.text((tx, ty), item["label"], fill=TEXT_COLOR, font=font)

    img.save(output_path)
    print(f"メニュー画像を生成しました: {output_path}")
    return output_path


def create_rich_menu():
    """
    リッチメニューを LINE に登録する

    1. リッチメニューオブジェクトを作成
    2. メニュー画像をアップロード
    3. デフォルトリッチメニューに設定
    """
    config.validate()
    configuration = Configuration(access_token=config.LINE_CHANNEL_ACCESS_TOKEN)

    # リッチメニューのエリア定義
    areas = []
    for i, item in enumerate(MENU_ITEMS):
        col = i % COLS
        row = i // COLS
        areas.append(
            RichMenuArea(
                bounds=RichMenuBounds(
                    x=col * CELL_W,
                    y=row * CELL_H,
                    width=CELL_W,
                    height=CELL_H,
                ),
                action=item["action"],
            )
        )

    # リッチメニューを作成
    rich_menu_request = RichMenuRequest(
        size=RichMenuSize(width=MENU_WIDTH, height=MENU_HEIGHT),
        selected=True,
        name="メインメニュー",
        chat_bar_text="メニューを開く",
        areas=areas,
    )

    with ApiClient(configuration) as api_client:
        api = MessagingApi(api_client)
        blob_api = MessagingApiBlob(api_client)

        # リッチメニューを作成
        result = api.create_rich_menu(rich_menu_request)
        rich_menu_id = result.rich_menu_id
        print(f"リッチメニューを作成しました: {rich_menu_id}")

        # 画像を生成してアップロード
        image_path = generate_menu_image()
        with open(image_path, "rb") as f:
            blob_api.set_rich_menu_image(
                rich_menu_id=rich_menu_id,
                body=f.read(),
                _headers={"Content-Type": "image/png"},
            )
        print("メニュー画像をアップロードしました")

        # デフォルトリッチメニューに設定
        api.set_default_rich_menu(rich_menu_id)
        print(f"デフォルトメニューに設定しました: {rich_menu_id}")

        return rich_menu_id


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="リッチメニューの管理")
    parser.add_argument(
        "command",
        choices=["create", "image"],
        help="create: メニューを作成して登録 / image: 画像のみ生成",
    )
    args = parser.parse_args()

    if args.command == "image":
        generate_menu_image()
    elif args.command == "create":
        create_rich_menu()
