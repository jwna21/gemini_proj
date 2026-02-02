import sys
import json
from pathlib import Path

TASKS_FILE = Path(__file__).parent / "tasks.json"

def get_tasks():
    try:
        return json.loads(TASKS_FILE.read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_tasks(tasks):
    TASKS_FILE.write_text(json.dumps(tasks, indent=2))

def list_tasks():
    tasks = get_tasks()
    if not tasks:
        print("할일이 없습니다.")
        return

    print("ID | 상태 | 할일")
    print("---|------|-----")
    for i, task in enumerate(tasks):
        # Assuming old format with 'done' key, default to False if not present
        status = "[x]" if task.get("done", False) else "[ ]"
        print(f"{i+1:<2} | {status}  | {task['text']}")

def add_task(text):
    tasks = get_tasks()
    tasks.append({"text": text, "done": False})
    save_tasks(tasks)
    print(f"추가됨: {text}")

def mark_task_done(task_id):
    tasks = get_tasks()
    if 0 < task_id <= len(tasks):
        tasks[task_id - 1]["done"] = True
        save_tasks(tasks)
        print(f"완료됨: {tasks[task_id - 1]['text']}")
    else:
        print("잘못된 ID입니다.")

def remove_task(task_id):
    tasks = get_tasks()
    if 0 < task_id <= len(tasks):
        removed_task = tasks.pop(task_id - 1)
        save_tasks(tasks)
        print(f"삭제됨: {removed_task['text']}")
    else:
        print("잘못된 ID입니다.")

def main():
    if len(sys.argv) < 2:
        list_tasks()
        print("\n사용법: python3 todo.py <명령> [인자]")
        print("명령: add, done, remove, list")
        return

    command = sys.argv[1]
    args = sys.argv[2:]

    if command == "list":
        list_tasks()
    elif command == "add":
        if not args:
            print("오류: 추가할 할일 내용을 입력하세요.")
            return
        add_task(" ".join(args))
    elif command == "done":
        if not args or not args[0].isdigit():
            print("오류: 완료할 할일의 ID를 숫자로 입력하세요.")
            return
        mark_task_done(int(args[0]))
    elif command == "remove":
        if not args or not args[0].isdigit():
            print("오류: 삭제할 할일의 ID를 숫자로 입력하세요.")
            return
        remove_task(int(args[0]))
    else:
        print(f"알 수 없는 명령: {command}")

if __name__ == "__main__":
    main()
