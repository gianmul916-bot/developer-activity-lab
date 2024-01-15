"""Kleine Aufgabenverwaltung für die Kommandozeile."""
import json
from pathlib import Path

DATA = Path("tasks.json")

def add_task(tasks, title):
    title = title.strip()
    if not title:
        raise ValueError("Aufgabe darf nicht leer sein")
    return tasks + [{"title": title, "done": False}]

def complete_task(tasks, number):
    if number < 1 or number > len(tasks):
        raise ValueError("Ungültige Nummer")
    result = [dict(task) for task in tasks]
    result[number - 1]["done"] = True
    return result

def main():
    tasks = json.loads(DATA.read_text(encoding="utf-8")) if DATA.exists() else []
    while True:
        print("\n1 Anzeigen | 2 Hinzufügen | 3 Erledigen | 4 Beenden")
        choice = input("Auswahl: ").strip()
        if choice == "1":
            for index, task in enumerate(tasks, 1):
                print(f"{index}. [{'x' if task['done'] else ' '}] {task['title']}")
        elif choice == "2":
            try:
                tasks = add_task(tasks, input("Aufgabe: "))
            except ValueError as error:
                print(error)
        elif choice == "3":
            try:
                tasks = complete_task(tasks, int(input("Nummer: ")))
            except ValueError as error:
                print(error)
        elif choice == "4":
            break
        else:
            print("Ungültige Auswahl")
        DATA.write_text(json.dumps(tasks, ensure_ascii=False, indent=2), encoding="utf-8")

if __name__ == "__main__":
    main()
