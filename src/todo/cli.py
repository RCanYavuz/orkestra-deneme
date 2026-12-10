"""Görev listesi: ekle / listele / tamamla. Veri JSON dosyasında tutulur."""

import argparse
import json
import os
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

# Varsayılan dosya; TODO_FILE ortam değişkeni ile değiştirilebilir
DEFAULT_FILE = "todos.json"


@dataclass
class Task:
    id: int
    title: str
    done: bool = False


class TaskStore:
    """JSON dosyası üzerinde görev okuma/yazma."""

    def __init__(self, path: Path) -> None:
        self.path = Path(path)

    def load(self) -> list[Task]:
        # Dosya yoksa boş liste
        if not self.path.exists():
            return []
        data = json.loads(self.path.read_text(encoding="utf-8"))
        return [Task(**item) for item in data]

    def save(self, tasks: list[Task]) -> None:
        # Önce geçici dosyaya yaz, sonra yer değiştir (yarım yazmayı önler)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.path.with_suffix(self.path.suffix + ".tmp")
        payload = json.dumps([asdict(t) for t in tasks], ensure_ascii=False, indent=2)
        tmp.write_text(payload, encoding="utf-8")
        tmp.replace(self.path)

    def add(self, title: str) -> Task:
        title = title.strip()
        if not title:
            raise ValueError("Görev başlığı boş olamaz.")
        tasks = self.load()
        next_id = max((t.id for t in tasks), default=0) + 1
        task = Task(id=next_id, title=title)
        tasks.append(task)
        self.save(tasks)
        return task

    def complete(self, task_id: int) -> Task:
        tasks = self.load()
        for task in tasks:
            if task.id == task_id:
                task.done = True
                self.save(tasks)
                return task
        raise KeyError(f"Görev bulunamadı: {task_id}")


def format_task(task: Task) -> str:
    mark = "x" if task.done else " "
    return f"[{mark}] {task.id}. {task.title}"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="todo", description="Basit görev listesi")
    parser.add_argument("--file", type=Path, help="JSON dosya yolu")
    sub = parser.add_subparsers(dest="command", required=True)

    add_p = sub.add_parser("add", help="Görev ekle")
    add_p.add_argument("title", nargs="+", help="Görev başlığı")

    list_p = sub.add_parser("list", help="Görevleri listele")
    list_p.add_argument("--pending", action="store_true", help="Sadece bekleyenler")

    done_p = sub.add_parser("done", help="Görevi tamamla")
    done_p.add_argument("id", type=int, help="Görev numarası")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    path = args.file or Path(os.environ.get("TODO_FILE", DEFAULT_FILE))
    store = TaskStore(path)

    try:
        if args.command == "add":
            task = store.add(" ".join(args.title))
            print(f"Eklendi: {format_task(task)}")
        elif args.command == "list":
            tasks = [t for t in store.load() if not (args.pending and t.done)]
            if not tasks:
                print("Henüz görev yok.")
            for task in tasks:
                print(format_task(task))
        elif args.command == "done":
            task = store.complete(args.id)
            print(f"Tamamlandı: {format_task(task)}")
    except (ValueError, KeyError) as exc:
        # KeyError mesajı tırnaklı gelir; args[0] ile sade metin al
        print(f"Hata: {exc.args[0]}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
