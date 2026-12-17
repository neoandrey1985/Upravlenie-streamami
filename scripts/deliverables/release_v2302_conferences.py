# -*- coding: utf-8 -*-
"""Конференции: фон на предпросмотре и эргономика лобби (v2.30.2).

Текст предыдущих разделов не удаляет. Повторный запуск обновляет штамп.
"""
import docx
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
P = "Управление_стримами_и_командами"
HEAD = "Конференции: фон и лобби (v2.30.2)"
STAMP = "Управление стримами и командами PRO · v2.30.2 · 17.12.2026"
SHORT = "v2.30.2 · 17.12.2026"
SHOT = ROOT / "build" / "shots" / "conferences.jpg"
if not SHOT.exists():
    SHOT = ROOT / "build" / "shots" / "conferences.png"

BODY = [
    "Перед входом в комнату — лобби как в «Планировании»: микрофон, камера, зеркало, шумоподавление, экономия CPU, запись только звука, E2EE, масштаб и сетка фонов.",
    "Выбранный фон применяется на предпросмотре и после входа: MediaPipe (.mjs/.wasm) отдаётся nginx с правильными MIME при nosniff, иначе маска не собирается.",
    "Чекбоксы и селекты в лобби не растягиваются на всю ширину; кнопки «Войти» и «Отмена» закреплены внизу диалога.",
    "Сквозное шифрование использует LiveKit E2EE worker; права участников своих комнат нормализуются так же, как у ритуалов.",
]


def bump_stamp(doc):
    n = 0
    for p in doc.paragraphs[:8]:
        if p.text.startswith("v2.") or "PRO · v2." in p.text:
            for r in p.runs:
                r.text = ""
            if p.runs:
                p.runs[0].text = STAMP if "PRO" in p.text or p.text.startswith("Управление") else SHORT
            else:
                p.text = STAMP
            n += 1
    return n


def main():
    files = [
        f"Руководство_пользователя_{P}.docx",
        f"Описание_{P}.docx",
        f"Иллюстрированное_описание_{P}.docx",
        f"Руководство_администратора_{P}.docx",
        f"Инструкция_по_развёртыванию_{P}.docx",
    ]
    for fn in files:
        path = ROOT / fn
        if not path.exists():
            print(fn, "missing")
            continue
        doc = docx.Document(path)
        stamped = bump_stamp(doc)
        if any(p.text.strip() == HEAD for p in doc.paragraphs):
            doc.save(path)
            print(fn, "stamp", stamped, "section already present")
            continue
        doc.add_paragraph(HEAD, style="Heading 1")
        for line in BODY:
            doc.add_paragraph(line, style="List Bullet")
        if "Иллюстрированное" in fn and SHOT.exists():
            doc.add_picture(str(SHOT), width=docx.shared.Cm(16))
        doc.save(path)
        print(fn, "stamp", stamped, "section added")


if __name__ == "__main__":
    main()
