import json
import os
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "quiz", "data")
OUT_DOCX = os.path.join(BASE_DIR, "Tong_Hop_Meo_Cong_Thuc_Giai_VLKT.docx")

CHAPTER_FILES = ["ch01.js", "ch02.js", "ch03.js", "ch04.js", "ch05.js", "ch06.js"]
LETTERS = ["A", "B", "C", "D"]


def parse_js_array(filepath, var_name):
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()
    prefix = f"window.{var_name}.push(..."
    idx = content.find(prefix)
    start = idx + len(prefix)
    end = content.rfind(");")
    return json.loads(content[start:end].strip())


def set_cell_shading(cell, color_hex):
    shading = OxmlElement("w:shd")
    shading.set(qn("w:fill"), color_hex)
    cell._tc.get_or_add_tcPr().append(shading)


def add_labeled_line(doc, label, text, label_color=RGBColor(0x1E, 0x3A, 0x8A), text_color=None, space_after=2):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.2)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    r_lbl = p.add_run(f"{label}: ")
    r_lbl.bold = True
    r_lbl.font.size = Pt(10)
    r_lbl.font.color.rgb = label_color
    r_txt = p.add_run(str(text))
    r_txt.font.size = Pt(10)
    if text_color:
        r_txt.font.color.rgb = text_color
    return p


def main():
    doc = Document()

    # Page margins
    for section in doc.sections:
        section.top_margin = Inches(0.6)
        section.bottom_margin = Inches(0.6)
        section.left_margin = Inches(0.65)
        section.right_margin = Inches(0.65)

    # Default font
    style = doc.styles["Normal"]
    style.font.name = "Arial"
    style.font.size = Pt(10.5)

    # Title
    title_p = doc.add_paragraph()
    title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title_p.paragraph_format.space_after = Pt(4)
    r_title = title_p.add_run("TỔNG HỢP MẸO, CÔNG THỨC & LỜI GIẢI\nVẬT LÝ KỸ THUẬT (208 CÂU)")
    r_title.bold = True
    r_title.font.size = Pt(16)
    r_title.font.color.rgb = RGBColor(0x0F, 0x2C, 0x59)

    sub_p = doc.add_paragraph()
    sub_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sub_p.paragraph_format.space_after = Pt(12)
    r_sub = sub_p.add_run("Gồm 13 Flashcard công thức cốt lõi + 208 câu trắc nghiệm (Chương 1 → Chương 6)")
    r_sub.italic = True
    r_sub.font.size = Pt(10)
    r_sub.font.color.rgb = RGBColor(0x47, 0x55, 0x69)

    # Part 1: Flashcards Cheat Sheet
    h1 = doc.add_heading("PHẦN 1: BẢNG CÔNG THỨC & MẸO CỐT LÕI (FLASHCARDS)", level=1)
    h1.runs[0].font.color.rgb = RGBColor(0x0F, 0x2C, 0x59)
    h1.runs[0].font.size = Pt(13)

    flashcards = parse_js_array(os.path.join(DATA_DIR, "flashcards.js"), "FLASHCARDS")
    table = doc.add_table(rows=1, cols=4)
    table.style = "Table Grid"
    hdr_cells = table.rows[0].cells
    headers = ["Chương / Chủ đề", "Công thức", "Đơn vị / Hằng số", "Bẫy & Mẹo nhanh"]
    for i, h_text in enumerate(headers):
        set_cell_shading(hdr_cells[i], "1E3A8A")
        p = hdr_cells[i].paragraphs[0]
        r = p.add_run(h_text)
        r.bold = True
        r.font.size = Pt(9.5)
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    for fc in flashcards:
        row_cells = table.add_row().cells
        c0 = row_cells[0].paragraphs[0]
        r0a = c0.add_run(fc["chapter"] + "\n")
        r0a.bold = True
        r0a.font.size = Pt(9)
        r0b = c0.add_run(fc["front"])
        r0b.font.size = Pt(9)

        c1 = row_cells[1].paragraphs[0]
        r1 = c1.add_run(fc["formula"])
        r1.font.size = Pt(9)

        c2 = row_cells[2].paragraphs[0]
        r2 = c2.add_run(fc["units"])
        r2.font.size = Pt(9)

        c3 = row_cells[3].paragraphs[0]
        r3a = c3.add_run("Bẫy: ")
        r3a.bold = True
        r3a.font.size = Pt(9)
        r3b = c3.add_run(fc["confuse"] + "\n")
        r3b.font.size = Pt(9)
        r3c = c3.add_run("Mẹo: ")
        r3c.bold = True
        r3c.font.size = Pt(9)
        r3d = c3.add_run(fc["tip"])
        r3d.font.size = Pt(9)

    doc.add_page_break()

    # Part 2: All 208 questions by chapter
    h2 = doc.add_heading("PHẦN 2: CHI TIẾT CÔNG THỨC, MẸO & LỜI GIẢI 208 CÂU", level=1)
    h2.runs[0].font.color.rgb = RGBColor(0x0F, 0x2C, 0x59)
    h2.runs[0].font.size = Pt(13)

    total_q = 0
    for ch_file in CHAPTER_FILES:
        items = parse_js_array(os.path.join(DATA_DIR, ch_file), "QUIZ_DATA")
        if not items:
            continue
        ch_title = items[0]["chapter"]
        ch_heading = doc.add_heading(f"{ch_title} ({len(items)} câu)", level=2)
        ch_heading.runs[0].font.color.rgb = RGBColor(0x1D, 0x4E, 0xD8)
        ch_heading.runs[0].font.size = Pt(12)

        for idx, q in enumerate(items, start=1):
            total_q += 1
            rep_tag = " ★ [Đại diện]" if q.get("isRepresentative") else ""
            warn_tag = " [CẦN KIỂM TRA PDF]" if q.get("pdfWarning") else ""

            p_q = doc.add_paragraph()
            p_q.paragraph_format.space_before = Pt(6)
            p_q.paragraph_format.space_after = Pt(2)
            p_q.paragraph_format.keep_with_next = True

            r_num = p_q.add_run(f"Câu {idx}")
            r_num.bold = True
            r_num.font.size = Pt(10.5)
            r_num.font.color.rgb = RGBColor(0x0F, 0x2C, 0x59)

            if rep_tag:
                r_rep = p_q.add_run(rep_tag)
                r_rep.bold = True
                r_rep.font.size = Pt(9.5)
                r_rep.font.color.rgb = RGBColor(0xB4, 0x53, 0x09)
            if warn_tag:
                r_w = p_q.add_run(warn_tag)
                r_w.bold = True
                r_w.font.size = Pt(9.5)
                r_w.font.color.rgb = RGBColor(0xDC, 0x26, 0x26)

            r_qtxt = p_q.add_run(f": {q['question']}")
            r_qtxt.font.size = Pt(10)

            ans_idx = q["answerIndex"]
            ans_text = f"{LETTERS[ans_idx]}. {q['options'][ans_idx]}"
            add_labeled_line(doc, "Đáp án", ans_text, label_color=RGBColor(0x15, 0x80, 0x3D))

            f_text = q["formula"]
            if q.get("formulaVars") and q["formulaVars"] != "—":
                f_text += f"  ({q['formulaVars']})"
            add_labeled_line(doc, "Công thức", f_text, label_color=RGBColor(0x1D, 0x4E, 0xD8))

            if q.get("quickTip"):
                add_labeled_line(doc, "Mẹo nhanh", q["quickTip"], label_color=RGBColor(0xB4, 0x53, 0x09))

            add_labeled_line(doc, "Giải", q["solution"], label_color=RGBColor(0x33, 0x41, 0x55), space_after=4)

            if q.get("pdfWarning"):
                add_labeled_line(
                    doc,
                    "Lưu ý PDF",
                    q["pdfWarning"],
                    label_color=RGBColor(0xDC, 0x26, 0x26),
                    text_color=RGBColor(0xDC, 0x26, 0x26),
                    space_after=4,
                )

    doc.save(OUT_DOCX)
    print(f"Exported {total_q} questions and {len(flashcards)} flashcards to {OUT_DOCX}")


if __name__ == "__main__":
    main()
