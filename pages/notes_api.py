"""
Page Object для Notes API.
Изолирует логику отправки HTTP-запросов от логики тестов.
"""

import requests


class NotesAPI:
    """Клиент для взаимодействия с Notes API."""

    def __init__(self, base_url: str = "http://127.0.0.1:8000"):
        self.base_url = base_url
        self.notes_url = f"{base_url}/notes"

    def get_all_notes(self):
        """GET /notes — получить список всех заметок."""
        return requests.get(self.notes_url)

    def create_note(self, payload: dict):
        """POST /notes — создать новую заметку."""
        return requests.post(self.notes_url, json=payload)

    def get_note_by_id(self, note_id):
        """GET /notes/{note_id} — получить заметку по ID."""
        return requests.get(f"{self.notes_url}/{note_id}")

    def update_note(self, note_id, payload: dict):
        """PUT /notes/{note_id} — обновить заметку по ID."""
        return requests.put(f"{self.notes_url}/{note_id}", json=payload)

    def delete_note(self, note_id):
        """DELETE /notes/{note_id} — удалить заметку по ID."""
        return requests.delete(f"{self.notes_url}/{note_id}")
