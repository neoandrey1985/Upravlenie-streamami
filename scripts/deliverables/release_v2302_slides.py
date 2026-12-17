#!/usr/bin/env python3
"""Обновляет слайд «Раздел «Конференции»» под фон/лобби (v2.30.2)."""
from pathlib import Path
from pptx import Presentation
from pptx.util import Pt, Emu
from pptx.dml.color import RGBColor

ROOT = Path(__file__).resolve().parents[2]
PPTX = ROOT / "Презентация_приложения.pptx"
VER = "v2.30.2"
TITLE = "Конференции: фон и лобби как в «Планировании»"
BULLETS = [
    "•  Фон на предпросмотре и в комнате: MediaPipe отдаётся с корректными MIME (.mjs/.wasm).",
    "•  Лобби: чекбоксы, масштаб и селекты не растягиваются; «Войти»/«Отмена» внизу диалога.",
    "•  Сквозное шифрование (E2EE): worker LiveKit на месте; права своих комнат нормализуются.",
]


def _set_runs(para, text, size=16, bold=False, color=RGBColor(0x1B, 0x27, 0x40)):
    if not para.runs:
        run = para.add_run()
    else:
        run = para.runs[0]
        for extra in para.runs[1:]:
            extra.text = ""
    run.text = text
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    run.font.name = "Segoe UI"


def main():
    prs = Presentation(str(PPTX))
    # Prefer an existing conferences-related slide; otherwise append.
    target = None
    for slide in prs.slides:
        for shape in slide.shapes:
            if not shape.has_text_frame:
                continue
            t = shape.text_frame.text or ""
            if "Конференц" in t or "фон на встрече" in t.lower() or "Фон на встрече" in t:
                target = slide
                break
        if target:
            break
    if target is None:
        target = prs.slides.add_slide(prs.slide_layouts[6] if len(prs.slide_layouts) > 6 else prs.slide_layouts[0])

    # Rewrite the first few text boxes we can find.
    texts = [VER + " · фон применяется на предпросмотре и в комнате", TITLE] + BULLETS
    boxes = [s for s in target.shapes if s.has_text_frame]
    if not boxes:
        # Minimal text box if the slide was blank.
        box = target.shapes.add_textbox(Emu(400000), Emu(400000), Emu(10000000), Emu(5000000))
        boxes = [box]
    # Put version/sub into first box, title into second if present, bullets into rest.
    if boxes:
        tf = boxes[0].text_frame
        tf.clear()
        p = tf.paragraphs[0]
        _set_runs(p, texts[0], size=14, color=RGBColor(0x5A, 0x6B, 0x85))
    if len(boxes) > 1:
        tf = boxes[1].text_frame
        tf.clear()
        p = tf.paragraphs[0]
        _set_runs(p, TITLE, size=26, bold=True)
        for line in BULLETS:
            p = tf.add_paragraph()
            _set_runs(p, line, size=16)
    else:
        tf = boxes[0].text_frame
        p = tf.add_paragraph()
        _set_runs(p, TITLE, size=22, bold=True)
        for line in BULLETS:
            p = tf.add_paragraph()
            _set_runs(p, line, size=15)

    # Stamp version on title slide if present.
    first = prs.slides[0]
    for shape in first.shapes:
        if shape.has_text_frame and "2.30." in (shape.text_frame.text or ""):
            for para in shape.text_frame.paragraphs:
                if "2.30." in (para.text or ""):
                    _set_runs(para, (para.text or "").replace("2.30.1", "2.30.2").replace("v2.30.0", VER), size=para.runs[0].font.size.pt if para.runs and para.runs[0].font.size else 14)
                    break

    prs.save(str(PPTX))
    print("updated", PPTX.name)


if __name__ == "__main__":
    main()
