"""
Factory для генерации тестовых данных заметок.
Позволяет создавать как случайные, так и предопределённые заметки.
"""

import random
import string


class NoteFactory:
    """Фабрика для генерации данных заметок."""

    # Готовые наборы данных для предсказуемых тестов
    VALID_NOTE = {
        "title": "Тестовая заметка",
        "content": "Это содержимое тестовой заметки"
    }

    UPDATED_NOTE = {
        "title": "Обновлённая заметка",
        "content": "Обновлённое содержимое заметки"
    }

    # Невалидные данные — пустые поля
    INVALID_NOTE_EMPTY = {
        "title": 123,
        "content": None
    }

    # Невалидные данные — отсутствуют обязательные поля
    INVALID_NOTE_MISSING_FIELDS = {}

    @staticmethod
    def random_note():
        """Генерирует заметку со случайными title и content."""
        random_suffix = "".join(random.choices(string.ascii_lowercase, k=6))
        return {
            "title": f"Заметка {random_suffix}",
            "content": f"Содержимое заметки {random_suffix}"
        }

    @staticmethod
    def note_with(title: str, content: str):
        """Создаёт заметку с указанными title и content."""
        return {"title": title, "content": content}
