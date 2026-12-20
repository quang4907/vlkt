import json
import os
import re
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(BASE_DIR, "raw")
QUIZ_DIR = os.path.join(BASE_DIR, "quiz")
DATA_DIR = os.path.join(QUIZ_DIR, "data")
INDEX_HTML = os.path.join(QUIZ_DIR, "index.html")

CHAPTER_RANGES = {
    "ch01": ("Chương 1: Cơ học", range(1, 11), 42),
    "ch02": ("Chương 2: Nhiệt học & Chất khí", range(11, 18), 39),
    "ch03": ("Chương 3: Tĩnh điện học", range(18, 26), 41),
    "ch04": ("Chương 4: Từ trường & Cảm ứng điện từ", range(26, 35), 44),
    "ch05": ("Chương 5: Thuyết tương đối hẹp", range(35, 39), 20),
    "ch06": ("Chương 6: Quang lượng tử", range(39, 44), 22),
}


def parse_js_array(filepath, var_name):
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()
    prefix = f"window.{var_name}.push(..."
    idx = content.find(prefix)
    if idx == -1:
        raise ValueError(f"Missing '{prefix}' in {filepath}")
    start = idx + len(prefix)
    end = content.rfind(");")
    if end == -1:
        raise ValueError(f"Missing closing ');' in {filepath}")
    json_str = content[start:end].strip()
    return json.loads(json_str)


def count_raw_questions(page_range):
    q_re = re.compile(r"Câu\s+(\d+)", re.IGNORECASE)
    found = []
    for p in page_range:
        txt_path = os.path.join(RAW_DIR, f"page_{p:02d}.txt")
        if os.path.exists(txt_path):
            with open(txt_path, "r", encoding="utf-8") as f:
                found.extend(q_re.findall(f.read()))
    return len(found), found


def main():
    target_ch = sys.argv[1] if len(sys.argv) > 1 else None
    html_content = ""
    if os.path.exists(INDEX_HTML):
        with open(INDEX_HTML, "r", encoding="utf-8") as f:
            html_content = f.read()

    all_ids = set()
    total_loaded = 0
    total_expected = 0
    errors = []
    warnings = []

    chapters = [target_ch] if target_ch else sorted(CHAPTER_RANGES.keys())
    print("=== AUDIT REPORT ===")
    for ch in chapters:
        if ch not in CHAPTER_RANGES:
            errors.append(f"Unknown chapter key: {ch}")
            continue
        title, p_range, expected_count = CHAPTER_RANGES[ch]
        total_expected += expected_count
        js_path = os.path.join(DATA_DIR, f"{ch}.js")
        raw_count, _ = count_raw_questions(p_range)

        if not os.path.exists(js_path):
            print(f"[{ch}] MISSING file {js_path} (expected ~{expected_count}, raw regex={raw_count})")
            continue

        try:
            items = parse_js_array(js_path, "QUIZ_DATA")
        except Exception as e:
            errors.append(f"[{ch}] JSON/JS parse error: {e}")
            continue

        total_loaded += len(items)
        rep_count = sum(1 for x in items if x.get("isRepresentative"))
        script_tag = f'src="data/{ch}.js"'
        in_html = script_tag in html_content

        ch_warnings = []
        for idx, q in enumerate(items):
            qid = q.get("id", f"MISSING_ID_{idx}")
            if qid in all_ids:
                errors.append(f"[{ch}] Duplicate ID: {qid}")
            all_ids.add(qid)

            opts = q.get("options", [])
            if not isinstance(opts, list) or len(opts) != 4 or any(not str(o).strip() for o in opts):
                errors.append(f"[{ch}] {qid}: invalid options (must be 4 non-empty strings)")

            ans = q.get("answerIndex")
            if ans not in (0, 1, 2, 3):
                errors.append(f"[{ch}] {qid}: invalid answerIndex={ans}")

            for req_field in ["question", "idea", "formula", "formulaVars", "solution"]:
                if not str(q.get(req_field, "")).strip():
                    errors.append(f"[{ch}] {qid}: empty '{req_field}'")

            traps = q.get("trapNotes", [])
            if not isinstance(traps, list) or len(traps) != 4:
                errors.append(f"[{ch}] {qid}: trapNotes must have 4 items")

            img = q.get("image")
            if img:
                img_abs = os.path.join(QUIZ_DIR, img)
                if not os.path.exists(img_abs):
                    errors.append(f"[{ch}] {qid}: missing image file '{img_abs}'")

            pw = q.get("pdfWarning")
            if pw:
                ch_warnings.append(f"{qid}: {pw}")

        if not in_html:
            errors.append(f"[{ch}] Script tag {script_tag} NOT found in index.html")

        status = "OK" if len(items) == expected_count else f"COUNT MISMATCH (got {len(items)}, expected {expected_count})"
        print(f"[{ch}] {title} | Loaded={len(items)} / Expected={expected_count} (raw_regex={raw_count}) | Rep={rep_count} | in_html={in_html} | {status}")
        if ch_warnings:
            for w in ch_warnings:
                print(f"   [WARN] {w}")
            warnings.extend(ch_warnings)

    fc_path = os.path.join(DATA_DIR, "flashcards.js")
    if os.path.exists(fc_path):
        try:
            fcs = parse_js_array(fc_path, "FLASHCARDS")
            print(f"[flashcards] Loaded={len(fcs)} cards")
        except Exception as e:
            errors.append(f"[flashcards] Parse error: {e}")

    print(f"--- SUMMARY: Loaded={total_loaded} / Expected={total_expected} | Warnings={len(warnings)} | Errors={len(errors)} ---")
    if errors:
        for e in errors:
            print("ERROR:", e)
        sys.exit(1)


if __name__ == "__main__":
    main()
