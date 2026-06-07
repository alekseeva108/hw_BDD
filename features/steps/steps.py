"""
Реализация шагов BDD-сценариев для Notes API.
Использует Page Object (NotesAPI) и Factory (NoteFactory).
"""

from behave import given, when, then
from pages.notes_api import NotesAPI
from factories.note_factory import NoteFactory

# Инициализируем Page Object
api = NotesAPI()


# ──────────────────────────────────────────
# GIVEN — подготовка данных
# ──────────────────────────────────────────

@given('подготовлена заметка с title "{title}" и content "{content}"')
def step_prepare_note(context, title, content):
    """Сохраняем payload заметки в контекст."""
    context.payload = NoteFactory.note_with(title, content)


@given('подготовлена заметка с пустыми полями')
def step_prepare_invalid_note(context):
    """Сохраняем невалидный payload в контекст."""
    context.payload = NoteFactory.INVALID_NOTE_EMPTY


@given('в системе существует заметка с title "{title}" и content "{content}"')
def step_create_existing_note(context, title, content):
    """Создаём заметку через API и сохраняем её ID."""
    payload = NoteFactory.note_with(title, content)
    response = api.create_note(payload)
    assert response.status_code == 200, f"Не удалось создать заметку: {response.text}"
    context.note_id = response.json()["id"]
    context.payload = payload


@given('в системе нет заметок')
def step_no_notes(context):
    """
    Удаляем все существующие заметки для чистоты теста.
    """
    all_notes = api.get_all_notes().json()
    for note in all_notes:
        api.delete_note(note["id"])


@given('несуществующий ID заметки {note_id:d}')
def step_nonexistent_id(context, note_id):
    """Сохраняем заведомо несуществующий ID."""
    context.note_id = note_id


# ──────────────────────────────────────────
# WHEN — действия
# ──────────────────────────────────────────

@when('отправляю запрос на создание заметки')
def step_send_create(context):
    context.response = api.create_note(context.payload)


@when('отправляю запрос на получение всех заметок')
def step_send_get_all(context):
    context.response = api.get_all_notes()


@when('отправляю запрос на получение заметки по её ID')
def step_send_get_by_id(context):
    context.response = api.get_note_by_id(context.note_id)


@when('отправляю запрос на получение заметки по ID {note_id:d}')
def step_send_get_by_invalid_id(context, note_id):
    context.response = api.get_note_by_id(note_id)


@when('отправляю запрос на обновление заметки с title "{title}" и content "{content}"')
def step_send_update(context, title, content):
    updated_payload = NoteFactory.note_with(title, content)
    context.response = api.update_note(context.note_id, updated_payload)


@when('отправляю запрос на обновление заметки с ID {note_id:d}')
def step_send_update_invalid_id(context, note_id):
    context.response = api.update_note(note_id, NoteFactory.UPDATED_NOTE)


@when('отправляю запрос на удаление заметки по её ID')
def step_send_delete(context):
    context.response = api.delete_note(context.note_id)


@when('отправляю запрос на удаление заметки с ID {note_id:d}')
def step_send_delete_invalid_id(context, note_id):
    context.response = api.delete_note(note_id)


# ──────────────────────────────────────────
# THEN — проверки
# ──────────────────────────────────────────

@then('статус ответа должен быть {status_code:d}')
def step_check_status(context, status_code):
    assert context.response.status_code == status_code, (
        f"Ожидался статус {status_code}, получен {context.response.status_code}. "
        f"Тело ответа: {context.response.text}"
    )


@then('ответ содержит title "{title}"')
def step_check_title(context, title):
    data = context.response.json()
    assert data["title"] == title, f"Ожидался title '{title}', получен '{data['title']}'"


@then('ответ содержит поле "{field}"')
def step_check_field(context, field):
    data = context.response.json()
    assert field in data, f"Поле '{field}' отсутствует в ответе: {data}"


@then('ответ содержит список заметок')
def step_check_list_not_empty(context):
    data = context.response.json()
    assert isinstance(data, list), f"Ожидался список, получено: {type(data)}"
    assert len(data) > 0, "Список заметок пустой, ожидался непустой"


@then('ответ содержит пустой список')
def step_check_empty_list(context):
    data = context.response.json()
    assert isinstance(data, list), f"Ожидался список, получено: {type(data)}"
    assert len(data) == 0, f"Ожидался пустой список, получено {len(data)} заметок"


@then('ответ содержит сообщение об удалении')
def step_check_delete_message(context):
    data = context.response.json()
    assert "detail" in data, f"Поле 'detail' отсутствует в ответе: {data}"
    assert "deleted" in data["detail"].lower(), (
        f"Сообщение об удалении не найдено в ответе: {data['detail']}"
    )
