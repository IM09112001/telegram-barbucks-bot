from typing import List
from telegram import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    KeyboardButton,
    ReplyKeyboardMarkup,
    ReplyKeyboardRemove,
    WebAppInfo
)


def build_menu(buttons: List, n_cols: int, header_buttons=None, footer_buttons=None) -> List[List]:
    menu = [buttons[i:i + n_cols] for i in range(0, len(buttons), n_cols)]
    if header_buttons:
        menu.insert(0, header_buttons)
    if footer_buttons:
        for i in footer_buttons:
            menu.append([i])
    return menu


def order_button() -> InlineKeyboardMarkup:
    "https://ruslanevent.github.io"
    return InlineKeyboardMarkup(build_menu([InlineKeyboardButton("Order coffee ☕️.", web_app=WebAppInfo(url="https://d514-188-113-194-253.ngrok-free.app"))], 1))


def button_for_ismoil() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(build_menu([InlineKeyboardButton("Order coffee ☕️. Ismoil", web_app=WebAppInfo(url="https://a055-188-113-194-228.ngrok-free.app"))], 1))
