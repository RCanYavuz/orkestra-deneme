"""Görev listesi testleri; her test pytest'in geçici klasörünü kullanır."""

import json

import pytest

from todo.cli import Task, TaskStore, format_task, main


@pytest.fixture
def store(tmp_path):
    return TaskStore(tmp_path / "todos.json")


def test_load_missing_file_returns_empty(store):
    assert store.load() == []


def test_add_assigns_incremental_ids(store):
    first = store.add("Süt al")
    second = store.add("Kod yaz")
    assert (first.id, second.id) == (1, 2)
    assert [t.title for t in store.load()] == ["Süt al", "Kod yaz"]


def test_add_rejects_blank_title(store):
    with pytest.raises(ValueError):
        store.add("   ")


def test_complete_marks_task_done(store):
    store.add("Test et")
    store.complete(1)
    assert store.load()[0].done is True


def test_complete_unknown_id_raises(store):
    with pytest.raises(KeyError):
        store.complete(99)


def test_saved_file_is_valid_utf8_json(store):
    store.add("Çay demle")
    data = json.loads(store.path.read_text(encoding="utf-8"))
    assert data == [{"id": 1, "title": "Çay demle", "done": False}]


def test_save_creates_missing_parent_dirs(tmp_path):
    # Üst klasörler yoksa save onları oluşturmalı
    path = tmp_path / "a" / "b" / "todos.json"
    TaskStore(path).save([Task(1, "Derin")])
    assert path.exists()


def test_format_task():
    assert format_task(Task(1, "A")) == "[ ] 1. A"
    assert format_task(Task(2, "B", done=True)) == "[x] 2. B"


def test_cli_add_list_done(tmp_path, capsys):
    file = str(tmp_path / "t.json")
    assert main(["--file", file, "add", "Rapor", "yaz"]) == 0
    assert main(["--file", file, "add", "Toplantı"]) == 0
    assert main(["--file", file, "done", "1"]) == 0
    capsys.readouterr()

    assert main(["--file", file, "list"]) == 0
    assert capsys.readouterr().out.splitlines() == ["[x] 1. Rapor yaz", "[ ] 2. Toplantı"]

    assert main(["--file", file, "list", "--pending"]) == 0
    assert capsys.readouterr().out.splitlines() == ["[ ] 2. Toplantı"]


def test_cli_uses_env_var(tmp_path, monkeypatch, capsys):
    file = tmp_path / "env.json"
    monkeypatch.setenv("TODO_FILE", str(file))
    assert main(["add", "Ortam"]) == 0
    assert file.exists()


def test_cli_done_unknown_returns_error(tmp_path, capsys):
    assert main(["--file", str(tmp_path / "t.json"), "done", "5"]) == 1
    assert "Görev bulunamadı: 5" in capsys.readouterr().err


def test_cli_list_empty(tmp_path, capsys):
    assert main(["--file", str(tmp_path / "t.json"), "list"]) == 0
    assert capsys.readouterr().out.strip() == "Henüz görev yok."
