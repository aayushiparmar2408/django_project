from pathlib import Path

files = [
    "manage.py",
    "stayfinder_project/settings.py",
    "stayfinder_project/urls.py",
    "stayfinder_project/wsgi.py",
    "stayfinder_project/asgi.py",
    "stayfinder_project/models.py",
]

for name in files:
    try:
        with open(name, encoding="utf-8") as file:
            line_count = sum(1 for _ in file)
        print(f"{name}: {line_count} lines")
    except FileNotFoundError:
        print(f"{name}: MISSING")