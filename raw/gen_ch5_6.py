import json, os

DATA_DIR = os.path.join("on-tap-vlkt", "quiz", "data")
INDEX_HTML = os.path.join("on-tap-vlkt", "quiz", "index.html")

def write_js(filename, var_name, items):
    path = os.path.join(DATA_DIR, filename)
    content = f"window.{var_name} = window.{var_name} || [];\nwindow.{var_name}.push(...{json.dumps(items, ensure_ascii=False, indent=2)});\n"
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

def ensure_script_in_html(ch_file):
    with open(INDEX_HTML, "r", encoding="utf-8") as f:
        html = f.read()
    tag = f'<script src="data/{ch_file}"></script>'
    if tag not in html:
        html = html.replace('<script src="data/flashcards.js"></script>', f'{tag}\n  <script src="data/flashcards.js"></script>')
        with open(INDEX_HTML, "w", encoding="utf-8") as f:
            f.write(html)

ch05 = [
  {
    "id": "ch05_001",
    "chapter": "Chương 5: Thuyết tương đối hẹp",
    "topic": "Tiên đề Einstein & tính tương đối không-thời gian",
    "difficulty": "easy",
    "isRepresentative": True,
    "patternGroup": "ch05_ly_thuyet_tien_de",
    "question": "Theo lý thuyết tương đối của Einstein, phát biểu nào sau đây là sai?",
    "image": None,
    "options": [
      "Thời gian phụ thuộc vào chuyển động",
      "Không gian phụ thuộc vào chuyển động",
      "Khoảng không gian không phụ thuộc vào chuyển động",
      "Khối lượng phụ thuộc vào chuyển động"
    ],
    "answerIndex": 2,
    "idea": "Nhớ bản chất thuyết tương đối hẹp: không có không gian/thời gian tuyệt đối; khi chuyển động nhanh (v gần c), thời gian giãn ra, độ dài co lại, khối lượng tăng lên.",
    "formula": "l = l₀√(1 − v²/c²); Δt = Δt₀ / √(1 − v²/c²); m = m₀ / √(1 − v²/c²)",
    "formulaVars": "l₀, Δt₀, m₀: độ dài, thời gian, khối lượng riêng; v: tốc độ (m/s); c = 3·10⁸ m/s",
    "quickTip": "Thấy 'không phụ thuộc vào chuyển động' gắn với không gian/thời gian/khối lượng trong thuyết tương đối hẹp là chọn ngay câu sai.",
    "trapNotes": [
      "Đúng theo thuyết tương đối (thời gian giãn nở)",
      "Đúng theo thuyết tương đối (co độ dài)",
      "Đáp án sai cần chọn: không gian CÓ phụ thuộc chuyển động",
      "Đúng theo thuyết tương đối (khối lượng tương đối tính tăng theo v)"
    ],
    "solution": "Trong thuyết tương đối hẹp, khoảng không gian (độ dài), khoảng thời gian và khối lượng đều phụ thuộc vào chuyển động của hệ quy chiếu.",
    "pdfWarning": None
  },
  {
    "id": "ch05_002",
    "chapter": "Chương 5: Thuyết tương đối hẹp",
    "topic": "Tiên đề Einstein & tính tương đối không-thời gian",
    "difficulty": "easy",
    "isRepresentative": False,
    "patternGroup": "ch05_ly_thuyet_tien_de",
    "question": "Chọn câu đúng: Theo thuyết tương đối hẹp thì:",
    "image": None,
    "options": [
      "Trạng thái của một vật là giống nhau trong mọi hệ qui chiếu quán tính",
      "Khối lượng của một vật có cùng trị số trong mọi hệ quy chiếu quán tính",
      "Các hiện tượng vật lý diễn ra như nhau trong mọi hệ quy chiếu quán tính.",
      "Khái niệm thời gian và không gian là như nhau trong mọi hệ quy chiếu quán tính."
    ],
    "answerIndex": 2,
    "idea": "Áp dụng nguyên lý tương đối Einstein (tiên đề 1): mọi định luật/hiện tượng vật lý diễn ra như nhau trong mọi hệ quy chiếu quán tính.",
    "formula": "Tiên đề 1 Einstein: Định luật vật lý bất biến trong mọi HQC quán tính",
    "formulaVars": "HQC quán tính: hệ quy chiếu chuyển động thẳng đều hoặc đứng yên",
    "quickTip": "Phân biệt 'hiện tượng/định luật vật lý như nhau' (đúng) với 'khối lượng/thời gian/trạng thái như nhau' (sai — cơ học cổ điển).",
    "trapNotes": [
      "Sai: trạng thái chuyển động (vận tốc, tọa độ) phụ thuộc HQC",
      "Sai: khối lượng tương đối tính phụ thuộc v",
      "Đúng: nội dung tiên đề 1 Einstein",
      "Sai: đây là quan điểm cơ học cổ điển Newton"
    ],
    "solution": "Theo tiên đề 1 của thuyết tương đối hẹp, các định luật và hiện tượng vật lý diễn ra như nhau trong mọi hệ quy chiếu quán tính.",
    "pdfWarning": None
  },
  {
    "id": "ch05_003",
    "chapter": "Chương 5: Thuyết tương đối hẹp",
    "topic": "Tiên đề Einstein & tính tương đối không-thời gian",
    "difficulty": "easy",
    "isRepresentative": False,
    "patternGroup": "ch05_ly_thuyet_tien_de",
    "question": "Chọn câu sai: Theo thuyết tương đối hẹp thì tốc độ ánh sáng truyền đi trong chân không c = 300.000 km/s",
    "image": None,
    "options": [
      "Bằng nhau trong mọi hệ quy chiếu quán tính.",
      "Không phụ thuộc vào phương truyền.",
      "Chỉ phụ thuộc vào tốc độ của nguồn phát.",
      "Là tốc độ giới hạn của mọi chuyển động."
    ],
    "answerIndex": 2,
    "idea": "Nhớ tiên đề 2 Einstein: tốc độ ánh sáng c trong chân không là hằng số tuyệt đối, KHÔNG phụ thuộc chuyển động của nguồn phát hay máy thu.",
    "formula": "c = 3·10⁸ m/s = const (mọi HQC quán tính)",
    "formulaVars": "c: tốc độ ánh sáng trong chân không (m/s)",
    "quickTip": "Thấy 'phụ thuộc tốc độ nguồn phát' là trái hoàn toàn tiên đề 2 → chọn ngay.",
    "trapNotes": [
      "Đúng theo tiên đề 2",
      "Đúng: đẳng hướng trong chân không",
      "Sai cần chọn: c không phụ thuộc tốc độ nguồn phát",
      "Đúng: v ≤ c với mọi hạt/tín hiệu"
    ],
    "solution": "Theo tiên đề 2 Einstein, tốc độ ánh sáng trong chân không không phụ thuộc vào phương truyền và chuyển động của nguồn sáng hay người quan sát.",
    "pdfWarning": None
  },
  {
    "id": "ch05_004",
    "chapter": "Chương 5: Thuyết tương đối hẹp",
    "topic": "Động lượng, khối lượng & năng lượng tương đối tính",
    "difficulty": "easy",
    "isRepresentative": True,
    "patternGroup": "ch05_ly_thuyet_nang_luong",
    "question": "Chọn câu đúng: Theo thuyết tương đối hẹp khi một vật đứng yên thì:",
    "image": None,
    "options": [
      "Năng lượng của vật bằng không",
      "Khối lượng của vật bằng không",
      "Động lượng của vật bằng không",
      "Tất cả đều sai"
    ],
    "answerIndex": 2,
    "idea": "Khi vật đứng yên (v = 0), vẫn còn khối lượng nghỉ m₀ và năng lượng nghỉ E₀ = m₀c², chỉ có động lượng p = mv = 0.",
    "formula": "p = m·v; E₀ = m₀c²",
    "formulaVars": "p: động lượng (kg·m/s), m₀: khối lượng nghỉ (kg), E₀: năng lượng nghỉ (J)",
    "quickTip": "Vật đứng yên (v=0) vẫn có E₀ = m₀c² ≠ 0 → loại A và B ngay, còn C.",
    "trapNotes": [
      "Sai: vật đứng yên vẫn có năng lượng nghỉ E₀ = m₀c²",
      "Sai: vật có khối lượng nghỉ m₀ ≠ 0",
      "Đúng: v = 0 nên động lượng p = m·0 = 0",
      "Sai vì C đúng"
    ],
    "solution": "Khi vật đứng yên (v = 0), động lượng p = mv = 0, trong khi vật vẫn có khối lượng nghỉ m₀ và năng lượng nghỉ E₀ = m₀c².",
    "pdfWarning": None
  },
  {
    "id": "ch05_005",
    "chapter": "Chương 5: Thuyết tương đối hẹp",
    "topic": "Tiên đề Einstein & tính tương đối không-thời gian",
    "difficulty": "easy",
    "isRepresentative": False,
    "patternGroup": "ch05_ly_thuyet_tien_de",
    "question": "Chọn câu đúng: Trong trường hợp nào thì cơ học cổ điển được coi là trường hợp riêng của cơ học tương đối tính?",
    "image": None,
    "options": [
      "Khi tốc độ vật v = c",
      "Khi tốc độ vật v << c",
      "Khi tốc độ vật v >> c",
      "Không có trường hợp nào"
    ],
    "answerIndex": 1,
    "idea": "Kiểm tra giới hạn của hệ số γ = 1/√(1 − v²/c²): khi nào γ ≈ 1 để ra lại công thức Newton?",
    "formula": "v << c ⇒ v²/c² ≈ 0 ⇒ γ ≈ 1",
    "formulaVars": "v: tốc độ vật, c: tốc độ ánh sáng",
    "quickTip": "Vật đời thường chuyển động rất chậm so với ánh sáng → v << c.",
    "trapNotes": [
      "Sai: khi v = c thì γ → ∞",
      "Đúng: khi v << c thì thuyết tương đối quy về cơ học Newton",
      "Sai: không vật nào có v > c",
      "Sai vì B đúng"
    ],
    "solution": "Khi v << c, tỉ số v²/c² ≈ 0 nên γ ≈ 1, các công thức tương đối tính trở về công thức cơ học cổ điển.",
    "pdfWarning": None
  },
  {
    "id": "ch05_006",
    "chapter": "Chương 5: Thuyết tương đối hẹp",
    "topic": "Động lượng, khối lượng & năng lượng tương đối tính",
    "difficulty": "easy",
    "isRepresentative": False,
    "patternGroup": "ch05_ly_thuyet_nang_luong",
    "question": "Chọn câu đúng: Theo thuyết tương đối hẹp, khi vật chuyển động thì năng lượng của vật",
    "image": None,
    "options": [
      "Chỉ có năng lượng nghỉ",
      "Chỉ có động năng",
      "Gồm năng lượng nghỉ và động năng",
      "Có thể có năng lượng nghỉ hoặc động năng"
    ],
    "answerIndex": 2,
    "idea": "Năng lượng toàn phần E = mc² luôn tách thành hai phần: năng lượng nghỉ E₀ = m₀c² cộng với động năng W_đ.",
    "formula": "E = mc² = E₀ + W_đ = m₀c² + W_đ",
    "formulaVars": "E: năng lượng toàn phần (J), E₀: năng lượng nghỉ (J), W_đ: động năng (J)",
    "quickTip": "Chuyển động thì có cả 'vốn' (năng lượng nghỉ) lẫn 'lãi' (động năng).",
    "trapNotes": [
      "Sai: thiếu động năng khi v > 0",
      "Sai: thiếu năng lượng nghỉ m₀c²",
      "Đúng: E = E₀ + W_đ",
      "Sai: luôn có cả hai khi vật có khối lượng nghỉ chuyển động"
    ],
    "solution": "Khi vật chuyển động, năng lượng toàn phần E = mc² = m₀c² + W_đ gồm cả năng lượng nghỉ và động năng.",
    "pdfWarning": None
  },
  {
    "id": "ch05_007",
    "chapter": "Chương 5: Thuyết tương đối hẹp",
    "topic": "Động lượng, khối lượng & năng lượng tương đối tính",
    "difficulty": "easy",
    "isRepresentative": False,
    "patternGroup": "ch05_ly_thuyet_nang_luong",
    "question": "Theo thuyết tương đối hẹp thì đối với hệ kín",
    "image": None,
    "options": [
      "Khối lượng nghỉ được bảo toàn",
      "Năng lượng nghỉ được bảo toàn",
      "Khối lượng tương đối tính được bảo toàn",
      "Năng lượng toàn phần được bảo toàn"
    ],
    "answerIndex": 3,
    "idea": "Trong phản ứng hạt nhân/tương đối tính, khối lượng nghỉ có thể chuyển hóa thành động năng nên không bảo toàn; chỉ năng lượng toàn phần E (và động lượng) được bảo toàn.",
    "formula": "∑E_trước = ∑E_sau (E = mc²)",
    "formulaVars": "E: năng lượng toàn phần của hệ kín (J)",
    "quickTip": "Nhớ định luật bảo toàn tổng quát nhất trong tương đối tính là Năng lượng toàn phần.",
    "trapNotes": [
      "Sai: khối lượng nghỉ không bảo toàn (có độ hụt khối Δm)",
      "Sai: E₀ = m₀c² không bảo toàn",
      "Thực tế m = E/c² cũng bảo toàn theo E, nhưng PDF chuẩn chọn D là định luật bảo toàn năng lượng toàn phần",
      "Đúng theo đáp án chuẩn"
    ],
    "solution": "Đối với hệ kín trong thuyết tương đối hẹp, năng lượng toàn phần luôn được bảo toàn.",
    "pdfWarning": None
  },
  {
    "id": "ch05_008",
    "chapter": "Chương 5: Thuyết tương đối hẹp",
    "topic": "Động lượng, khối lượng & năng lượng tương đối tính",
    "difficulty": "easy",
    "isRepresentative": False,
    "patternGroup": "ch05_ly_thuyet_nang_luong",
    "question": "Chọn câu sai: Phôtôn ứng với một bức xạ có:",
    "image": None,
    "options": [
      "Khối lượng tương đối tính bằng không",
      "Khối lượng nghỉ bằng không",
      "Năng lượng nghỉ bằng không",
      "Tốc độ v = c"
    ],
    "answerIndex": 0,
    "idea": "Phôtôn có khối lượng nghỉ m₀ = 0 và năng lượng nghỉ E₀ = 0, nhưng luôn bay với tốc độ c và mang năng lượng ε = hf nên có khối lượng tương đối tính m = ε/c² ≠ 0.",
    "formula": "m₀ = 0; m = ε/c² = hf/c² ≠ 0",
    "formulaVars": "m₀: khối lượng nghỉ, m: khối lượng tương đối tính, ε = hf: năng lượng photon",
    "quickTip": "Photon không đứng yên được nên m₀ = 0, nhưng nó có năng lượng nên m = E/c² khác 0!",
    "trapNotes": [
      "Sai cần chọn: photon có khối lượng tương đối tính m = hf/c² ≠ 0",
      "Đúng: photon có m₀ = 0",
      "Đúng: E₀ = m₀c² = 0",
      "Đúng: photon luôn truyền với tốc độ c trong chân không"
    ],
    "solution": "Phôtôn có khối lượng nghỉ bằng 0 nhưng mang năng lượng ε = hf nên khối lượng tương đối tính m = hf/c² ≠ 0.",
    "pdfWarning": None
  },
  {
    "id": "ch05_009",
    "chapter": "Chương 5: Thuyết tương đối hẹp",
    "topic": "Độ tăng khối lượng tương đối tính",
    "difficulty": "medium",
    "isRepresentative": True,
    "patternGroup": "ch05_khoi_luong",
    "question": "Khối lượng của hạt α tăng thêm bao nhiêu nếu tăng vận tốc của nó từ 0 đến 0,9 lần vận tốc ánh sáng? Biết khối lượng hạt α là 6,67·10⁻²⁷ kg.",
    "image": None,
    "options": [
      "Δm = 5,6·10⁻²⁷ (kg)",
      "Δm = 6,6·10⁻²⁷ (kg)",
      "Δm = 7,6·10⁻²⁷ (kg)",
      "Δm = 8,6·10⁻²⁷ (kg)"
    ],
    "answerIndex": 3,
    "idea": "Tính hệ số Lorentz γ tại v = 0,9c, rồi tính độ tăng khối lượng Δm = m − m₀ = m₀(γ − 1).",
    "formula": "Δm = m₀ · (1/√(1 − v²/c²) − 1)",
    "formulaVars": "m₀ = 6,67·10⁻²⁷ kg; v/c = 0,9",
    "quickTip": "Casio 580VN: bấm 6.67×10^-27 × (1/√(1 - 0.9²) - 1) = 8.63×10⁻²⁷ → chọn D.",
    "trapNotes": [
      "Nhầm số",
      "Nhầm số (gần với m₀)",
      "Bấm nhầm m₀ hoặc làm tròn sai (ghi chú tay trên PDF tính nhầm sang C)",
      "Đúng: 8,63·10⁻²⁷ kg ≈ 8,6·10⁻²⁷ kg"
    ],
    "solution": "γ = 1/√(1 − 0,9²) ≈ 2,294. Δm = 6,67·10⁻²⁷ · (2,294 − 1) ≈ 8,63·10⁻²⁷ kg.",
    "pdfWarning": None
  },
  {
    "id": "ch05_010",
    "chapter": "Chương 5: Thuyết tương đối hẹp",
    "topic": "Biến đổi Lorentz (tọa độ x', t')",
    "difficulty": "medium",
    "isRepresentative": True,
    "patternGroup": "ch05_lorentz",
    "question": "Người quan sát S gán các tọa độ không thời gian: x = 100 km, t = 200 μs cho một biến cố. Hỏi tọa độ của biến cố này trong hệ S', chuyển động theo chiều x tăng với vận tốc 0,950c?",
    "image": None,
    "options": [
      "x' = 117710 m",
      "x' = 127710 m",
      "x' = 147710 m",
      "x' = 137710 m"
    ],
    "answerIndex": 3,
    "idea": "Đổi x về mét (10⁵ m) và t về giây (200·10⁻⁶ s), dùng biến đổi Lorentz thuận từ S sang S' (chuyển động theo +x với vận tốc V = 0,95c).",
    "formula": "x' = (x − V·t) / √(1 − V²/c²)",
    "formulaVars": "x = 100 km = 10⁵ m; t = 200 μs = 2·10⁻⁴ s; V = 0,950·3·10⁸ m/s",
    "quickTip": "Bấm 580VN: (10^5 - 0.95*3*10^8*200*10^-6) / √(1 - 0.95²) = 137710.2 m → D.",
    "trapNotes": [
      "Sai số",
      "Sai số",
      "Sai số",
      "Đúng: x' ≈ 137710 m"
    ],
    "solution": "V·t = 0,95·3·10⁸·2·10⁻⁴ = 57000 m. x' = (100000 − 57000)/√(1 − 0,95²) = 43000 / 0,31225 ≈ 137710 m.",
    "pdfWarning": None
  },
  {
    "id": "ch05_011",
    "chapter": "Chương 5: Thuyết tương đối hẹp",
    "topic": "Co độ dài tương đối tính",
    "difficulty": "easy",
    "isRepresentative": True,
    "patternGroup": "ch05_co_do_dai",
    "question": "Một cây sào nằm song song với trục Ox của hệ quy chiếu S, chuyển động dọc theo trục này với vận tốc 0,630c. Độ dài tĩnh của sào là 1,70 m. Hỏi độ dài của sào đo được trong hệ quy chiếu S?",
    "image": None,
    "options": [
      "1,12 m",
      "1,22 m",
      "1,32 m",
      "1,42 m"
    ],
    "answerIndex": 2,
    "idea": "Sào chuyển động dọc trục Ox so với S → độ dài đo trong S bị co ngắn hơn độ dài riêng (tĩnh) l₀ = 1,70 m.",
    "formula": "l = l₀ · √(1 − v²/c²)",
    "formulaVars": "l₀ = 1,70 m (độ dài tĩnh); v/c = 0,630",
    "quickTip": "Bấm 580VN: 1.7 * √(1 - 0.63²) = 1.320 m → C.",
    "trapNotes": [
      "Sai số",
      "Sai số",
      "Đúng: l = 1,32 m",
      "Sai số"
    ],
    "solution": "l = 1,70 · √(1 − 0,630²) = 1,70 · 0,7766 ≈ 1,32 m.",
    "pdfWarning": None
  },
  {
    "id": "ch05_012",
    "chapter": "Chương 5: Thuyết tương đối hẹp",
    "topic": "Co độ dài tương đối tính",
    "difficulty": "easy",
    "isRepresentative": False,
    "patternGroup": "ch05_co_do_dai",
    "question": "Một vật phải có vận tốc bằng bao nhiêu để kích thước của nó theo phương chuyển động giảm đi 3 lần?",
    "image": None,
    "options": [
      "v ≈ 0,83·10⁸ m/s",
      "v ≈ 1,83·10⁸ m/s",
      "v ≈ 2,83·10⁸ m/s",
      "v ≈ 3,83·10⁸ m/s"
    ],
    "answerIndex": 2,
    "idea": "Kích thước giảm 3 lần nghĩa là l = l₀/3, suy ra √(1 − v²/c²) = 1/3 rồi giải tìm v.",
    "formula": "l/l₀ = √(1 − v²/c²) = 1/3 ⇒ v = c·√(1 − 1/9)",
    "formulaVars": "c = 3·10⁸ m/s",
    "quickTip": "Loại D ngay vì 3,83·10⁸ > c! Bấm 3×10^8 × √(8/9) = 2,828·10⁸ → C.",
    "trapNotes": [
      "Quá nhỏ (ứng với v/c ≈ 0,28)",
      "Quá nhỏ",
      "Đúng: 2,83·10⁸ m/s",
      "Vô lý vì vượt quá tốc độ ánh sáng c = 3·10⁸ m/s"
    ],
    "solution": "√(1 − v²/c²) = 1/3 ⇒ v²/c² = 8/9 ⇒ v = (2√2/3)·3·10⁸ ≈ 2,83·10⁸ m/s.",
    "pdfWarning": None
  },
  {
    "id": "ch05_013",
    "chapter": "Chương 5: Thuyết tương đối hẹp",
    "topic": "Độ tăng khối lượng tương đối tính",
    "difficulty": "easy",
    "isRepresentative": False,
    "patternGroup": "ch05_khoi_luong",
    "question": "Khối lượng của hạt α thay đổi bao nhiêu nếu tăng vận tốc của nó từ 0 đến 0,85 lần vận tốc ánh sáng?",
    "image": None,
    "options": [
      "0,59 lần",
      "0,69 lần",
      "0,79 lần",
      "0,89 lần"
    ],
    "answerIndex": 3,
    "idea": "Tính tỉ lệ độ tăng khối lượng Δm/m₀ = (m − m₀)/m₀ = γ − 1 khi v = 0,85c.",
    "formula": "Δm / m₀ = 1/√(1 − v²/c²) − 1",
    "formulaVars": "v/c = 0,85",
    "quickTip": "Bấm 580VN: 1/√(1 - 0.85²) - 1 = 0.898 → gần nhất trong PDF là 0,89 lần (D).",
    "trapNotes": [
      "Sai số",
      "Sai số",
      "Sai số",
      "Đáp án PDF chọn D (tính chính xác là 0,898 ≈ 0,90, PDF làm tròn/đánh máy 0,89)"
    ],
    "solution": "Δm/m₀ = 1/√(1 − 0,85²) − 1 = 1,898 − 1 = 0,898 (PDF chọn 0,89 lần).",
    "pdfWarning": "Tính chính xác là 0,898 lần (làm tròn 0,90), đáp án D ghi 0,89 lần."
  },
  {
    "id": "ch05_014",
    "chapter": "Chương 5: Thuyết tương đối hẹp",
    "topic": "Biến đổi Lorentz (tọa độ x', t')",
    "difficulty": "hard",
    "isRepresentative": False,
    "patternGroup": "ch05_lorentz",
    "question": "Một hành khách ngồi phía sau tên lửa bắn một viên đạn vào một bia ở đầu mũi tên lửa. Độ dài tên lửa là 60 m và vận tốc của viên đạn trong hệ quy chiếu gắn với hành khách là 0,8c. Thời gian bay của viên đạn đối với một quan sát viên mặt đất bằng bao nhiêu biết rằng vận tốc của tên lửa đối với mặt đất là 0,6c?",
    "image": None,
    "options": [
      "4,63·10⁻⁷ s",
      "5,63·10⁻⁷ s",
      "6,63·10⁻⁷ s",
      "7,63·10⁻⁷ s"
    ],
    "answerIndex": 0,
    "idea": "Trong hệ tên lửa S', đạn đi từ x'₁=0, t'₁=0 đến x'₂=60 m, t'₂=l₀/u' = 60/(0,8c). Dùng biến đổi Lorentz ngược về mặt đất S: t = γ(t' + V·x'/c²).",
    "formula": "t = (t' + V·x'/c²) / √(1 − V²/c²), với t' = l₀/u', x' = l₀",
    "formulaVars": "l₀ = 60 m, u' = 0,8c, V = 0,6c",
    "quickTip": "Bấm 580VN: (60/(0.8*3e8) + 0.6*60/3e8) / √(1 - 0.6²) = 4.625×10⁻⁷ → A.",
    "trapNotes": [
      "Đúng: 4,625·10⁻⁷ s ≈ 4,63·10⁻⁷ s",
      "Sai số",
      "Bẫy: lấy l/V = 60·√(1−0,6²)/(0,6c) không đúng bản chất cộng vận tốc (chữ viết tay trên PDF khoanh nhầm C)",
      "Sai số"
    ],
    "solution": "Trong S': t' = 60/(0,8·3·10⁸) = 2,5·10⁻⁷ s, x' = 60 m. Về mặt đất: t = (2,5·10⁻⁷ + 0,6·60/3·10⁸)/0,8 = 3,7·10⁻⁷/0,8 = 4,625·10⁻⁷ s.",
    "pdfWarning": None
  },
  {
    "id": "ch05_015",
    "chapter": "Chương 5: Thuyết tương đối hẹp",
    "topic": "Biến đổi Lorentz (tọa độ x', t')",
    "difficulty": "easy",
    "isRepresentative": False,
    "patternGroup": "ch05_lorentz",
    "question": "Một hành khách ngồi phía sau tên lửa bắn một viên đạn vào một bia ở đầu mũi tên lửa. Độ dài tên lửa là 60 m và vận tốc của viên đạn trong hệ quy chiếu gắn với hành khách là 0,8c. Sau thời gian bao lâu (theo thời gian của hành khách) thì viên đạn đến đích?",
    "image": None,
    "options": [
      "2,5·10⁻⁷ s",
      "3,5·10⁻⁷ s",
      "4,5·10⁻⁷ s",
      "5,5·10⁻⁷ s"
    ],
    "answerIndex": 0,
    "idea": "Cả hành khách và tên lửa đứng yên trong cùng hệ quy chiếu S' → chỉ cần lấy độ dài riêng chia vận tốc đạn trong S'.",
    "formula": "t' = l₀ / u'",
    "formulaVars": "l₀ = 60 m, u' = 0,8c = 2,4·10⁸ m/s",
    "quickTip": "Không cần γ! Bấm 60 / (0.8 * 3e8) = 2.5×10⁻⁷ s → A.",
    "trapNotes": [
      "Đúng: 2,5·10⁻⁷ s",
      "Sai số",
      "Sai số",
      "Sai số"
    ],
    "solution": "t' = l₀ / u' = 60 / (0,8 · 3·10⁸) = 2,5·10⁻⁷ s.",
    "pdfWarning": None
  },
  {
    "id": "ch05_016",
    "chapter": "Chương 5: Thuyết tương đối hẹp",
    "topic": "Co độ dài tương đối tính",
    "difficulty": "easy",
    "isRepresentative": False,
    "patternGroup": "ch05_co_do_dai",
    "question": "Khi hai tên lửa A và B bay lại gặp nhau, hoa tiêu của tên lửa A thấy rằng tên lửa của mình đi qua mũi tên lửa B hết 5·10⁻⁷ s. Biết rằng khi đứng yên tên lửa A có độ dài là 90 m. Vận tốc tương đối của hai tên lửa là:",
    "image": None,
    "options": [
      "0,3c",
      "0,4c",
      "0,5c",
      "0,6c"
    ],
    "answerIndex": 3,
    "idea": "Hoa tiêu trên A đứng yên so với A nên đo độ dài riêng l₀ = 90 m của A; mũi tên lửa B lướt qua chiều dài 90 m đó trong 5·10⁻⁷ s.",
    "formula": "v = l₀ / t",
    "formulaVars": "l₀ = 90 m, t = 5·10⁻⁷ s",
    "quickTip": "90 / (5×10⁻⁷) = 1,8·10⁸ m/s = 0,6c → D.",
    "trapNotes": [
      "Sai số",
      "Sai số",
      "Sai số",
      "Đúng: 0,6c"
    ],
    "solution": "v = l₀ / t = 90 / (5·10⁻⁷) = 1,8·10⁸ m/s = 0,6c.",
    "pdfWarning": None
  },
  {
    "id": "ch05_017",
    "chapter": "Chương 5: Thuyết tương đối hẹp",
    "topic": "Co độ dài tương đối tính",
    "difficulty": "easy",
    "isRepresentative": False,
    "patternGroup": "ch05_co_do_dai",
    "question": "Một quan sát viên mặt đất O thấy rằng một tên lửa phải mất 5·10⁻⁷ s để bay hết quãng đường 90 m giữa hai điểm mốc đứng yên đối với O. Vận tốc của tên lửa đối với O là bao nhiêu?",
    "image": None,
    "options": [
      "0,5c",
      "0,6c",
      "0,7c",
      "0,8c"
    ],
    "answerIndex": 1,
    "idea": "Cả quãng đường 90 m và thời gian 5·10⁻⁷ s đều đo trong cùng hệ quy chiếu mặt đất O → chia trực tiếp.",
    "formula": "v = s / t",
    "formulaVars": "s = 90 m, t = 5·10⁻⁷ s",
    "quickTip": "90 / (5×10⁻⁷) / (3×10⁸) = 0,6 → B.",
    "trapNotes": [
      "Sai số",
      "Đúng: 0,6c",
      "Sai số",
      "Sai số"
    ],
    "solution": "v = 90 / (5·10⁻⁷) = 1,8·10⁸ m/s = 0,6c.",
    "pdfWarning": None
  },
  {
    "id": "ch05_018",
    "chapter": "Chương 5: Thuyết tương đối hẹp",
    "topic": "Biến đổi Lorentz (tọa độ x', t')",
    "difficulty": "medium",
    "isRepresentative": False,
    "patternGroup": "ch05_lorentz",
    "question": "Các tọa độ của một chớp sáng do O đo được là x = 100 km ở thời điểm 5·10⁻⁴ s. Tọa độ x' của chớp sáng đối với người quan sát viên O' chuyển động so với O với vận tốc -0,8c dọc theo trục Ox là bao nhiêu?",
    "image": None,
    "options": [
      "167 km",
      "267 km",
      "367 km",
      "467 km"
    ],
    "answerIndex": 2,
    "idea": "Chú ý dấu âm của vận tốc V = -0,8c trong biến đổi Lorentz: x' = γ(x − V·t) nên −V·t thành +0,8c·t.",
    "formula": "x' = (x − V·t) / √(1 − V²/c²)",
    "formulaVars": "x = 100 km, t = 5·10⁻⁴ s, V = -0,8c = -2,4·10⁵ km/s",
    "quickTip": "Bấm theo km: (100 - (-0.8*300000*5e-4)) / √(1 - 0.8²) = 220 / 0.6 = 366.7 km → C.",
    "trapNotes": [
      "Sai số",
      "Sai số",
      "Đúng: 366,7 km ≈ 367 km",
      "Sai số"
    ],
    "solution": "V·t = −0,8·3·10⁵·5·10⁻⁴ = −120 km. x' = (100 − (−120)) / 0,6 = 220 / 0,6 ≈ 367 km.",
    "pdfWarning": None
  },
  {
    "id": "ch05_019",
    "chapter": "Chương 5: Thuyết tương đối hẹp",
    "topic": "Biến đổi Lorentz (tọa độ x', t')",
    "difficulty": "medium",
    "isRepresentative": False,
    "patternGroup": "ch05_lorentz",
    "question": "Các tọa độ của một chớp sáng do O đo được là x = 100 km ở thời điểm 5·10⁻⁴ s. Thời gian t' của chớp sáng đối với người quan sát viên O' chuyển động so với O với vận tốc -0,8c dọc theo trục Ox là bao nhiêu?",
    "image": None,
    "options": [
      "12,8·10⁻⁴ s",
      "13,8·10⁻⁴ s",
      "14,8·10⁻⁴ s",
      "15,8·10⁻⁴ s"
    ],
    "answerIndex": 0,
    "idea": "Dùng biến đổi Lorentz cho thời gian t' = γ(t − V·x/c²), chú ý V = -0,8c mang dấu âm và đổi x = 10⁵ m.",
    "formula": "t' = (t − V·x/c²) / √(1 − V²/c²)",
    "formulaVars": "t = 5·10⁻⁴ s, x = 100 km = 10⁵ m, V = -0,8c",
    "quickTip": "Bấm 580VN: (5e-4 - (-0.8)*10^5/3e8) / 0.6 = 1.278×10⁻³ = 12.8×10⁻⁴ s → A.",
    "trapNotes": [
      "Đúng: 12,78·10⁻⁴ s ≈ 12,8·10⁻⁴ s",
      "Sai số",
      "Sai số",
      "Sai số"
    ],
    "solution": "t' = (5·10⁻⁴ + 0,8·10⁵/(3·10⁸)) / 0,6 = (5·10⁻⁴ + 2,67·10⁻⁴)/0,6 = 12,78·10⁻⁴ s.",
    "pdfWarning": None
  },
  {
    "id": "ch05_020",
    "chapter": "Chương 5: Thuyết tương đối hẹp",
    "topic": "Co độ dài tương đối tính",
    "difficulty": "medium",
    "isRepresentative": False,
    "patternGroup": "ch05_co_do_dai",
    "question": "Một máy bay chuyển động với vận tốc 600 m/s đối với mặt đất. Đối với một quan sát viên mặt đất độ dài máy bay bị co ngắn bao nhiêu nếu độ dài riêng của máy bay là 60 m?",
    "image": None,
    "options": [
      "1,20·10⁻¹⁰ m",
      "1,20·10⁻¹¹ m",
      "1,20·10⁻¹² m",
      "1,20·10⁻¹³ m"
    ],
    "answerIndex": 0,
    "idea": "Vì v = 600 m/s << c nên bấm trực tiếp √(1 − v²/c²) trên máy tính có thể bị làm tròn thành 1! Phải dùng xấp xỉ nhị thức Δl ≈ ½·l₀·(v/c)².",
    "formula": "Δl = l₀ − l = l₀[1 − √(1 − v²/c²)] ≈ ½ · l₀ · (v/c)²",
    "formulaVars": "l₀ = 60 m, v = 600 m/s, c = 3·10⁸ m/s",
    "quickTip": "Cấm bấm 60*(1 - √(1 - (600/3e8)²)) vì máy tính dễ mất chữ số có nghĩa! Bấm 0.5 * 60 * (600/3e8)² = 1.2×10⁻¹⁰ m → A.",
    "trapNotes": [
      "Đúng: 1,20·10⁻¹⁰ m",
      "Sai bậc 10",
      "Sai bậc 10",
      "Sai bậc 10"
    ],
    "solution": "Δl ≈ 0,5 · 60 · (600 / 3·10⁸)² = 30 · (2·10⁻⁶)² = 1,20·10⁻¹⁰ m.",
    "pdfWarning": None
  }
]

ch06 = [
  {
    "id": "ch06_001",
    "chapter": "Chương 6: Quang lượng tử",
    "topic": "Thuyết photon ánh sáng",
    "difficulty": "easy",
    "isRepresentative": True,
    "patternGroup": "ch06_ly_thuyet_photon",
    "question": "Theo thuyết photon ánh sáng, phát biểu nào dưới đây là sai?",
    "image": None,
    "options": [
      "Phân tử, nguyên tử phát xạ hay hấp thụ ánh sáng, cũng có nghĩa là chúng phát xạ hay hấp thụ phôtôn",
      "Ánh sáng được cấu tạo bởi các hạt phôtôn",
      "Năng lượng của các phôtôn ánh sáng là như nhau, không phụ thuộc tần số của ánh sáng",
      "Trong chân không, các phôtôn chuyển động với tốc độ c = 3·10⁸ m/s"
    ],
    "answerIndex": 2,
    "idea": "Kiểm tra công thức năng lượng photon ε = hf: năng lượng phụ thuộc tỷ lệ thuận với tần số f.",
    "formula": "ε = h·f = h·c / λ",
    "formulaVars": "ε: năng lượng photon (J), h = 6,625·10⁻³⁴ J·s, f: tần số (Hz)",
    "quickTip": "Thấy 'năng lượng các photon như nhau, không phụ thuộc tần số' là sai hiển nhiên → C.",
    "trapNotes": [
      "Đúng theo thuyết lượng tử",
      "Đúng theo thuyết photon",
      "Sai cần chọn: ε = hf phụ thuộc vào tần số f",
      "Đúng trong chân không"
    ],
    "solution": "Năng lượng mỗi phôtôn là ε = hf, phụ thuộc trực tiếp vào tần số ánh sáng.",
    "pdfWarning": None
  },
  {
    "id": "ch06_002",
    "chapter": "Chương 6: Quang lượng tử",
    "topic": "Thuyết photon ánh sáng",
    "difficulty": "easy",
    "isRepresentative": False,
    "patternGroup": "ch06_ly_thuyet_photon",
    "question": "Khi nói về thuyết photon ánh sáng, phát biểu nào sau đây là đúng?",
    "image": None,
    "options": [
      "Năng lượng phôtôn càng nhỏ khi cường độ chùm ánh sáng càng nhỏ",
      "Phôtôn có thể chuyển động hay đứng yên tùy thuộc vào nguồn sáng chuyển động hay đứng yên",
      "Năng lượng của phôtôn càng lớn khi tần số của ánh sáng ứng với phôtôn đó càng nhỏ",
      "Ánh sáng được cấu tạo bởi các hạt phôtôn"
    ],
    "answerIndex": 3,
    "idea": "Phân biệt năng lượng 1 photon (ε = hf, không phụ thuộc cường độ) với trạng thái chuyển động của photon (không bao giờ đứng yên).",
    "formula": "ε = h·f",
    "formulaVars": "ε: năng lượng 1 photon, f: tần số",
    "quickTip": "Cường độ chỉ quyết định SỐ lượng photon, không quyết định năng lượng 1 photon.",
    "trapNotes": [
      "Sai: năng lượng 1 photon chỉ phụ thuộc f, không phụ thuộc cường độ",
      "Sai: photon không tồn tại ở trạng thái đứng yên",
      "Sai: f càng lớn thì ε càng lớn",
      "Đúng theo thuyết photon Einstein"
    ],
    "solution": "Theo thuyết photon, ánh sáng được tạo thành bởi các hạt gọi là phôtôn.",
    "pdfWarning": None
  },
  {
    "id": "ch06_003",
    "chapter": "Chương 6: Quang lượng tử",
    "topic": "Bức xạ nhiệt & Vật đen tuyệt đối",
    "difficulty": "easy",
    "isRepresentative": True,
    "patternGroup": "ch06_ly_thuyet_bxc",
    "question": "Trong các phát biểu sau đây, phát biểu nào là sai?",
    "image": None,
    "options": [
      "Một vật bất kỳ phát xạ yếu hơn vật đen tuyệt đối ở cùng bước sóng và nhiệt độ",
      "Một vật bất kỳ phải có khả năng hấp thụ được bước sóng λ thì mới có khả năng phát xạ ra bước sóng λ",
      "Vật đen tuyệt đối có khả năng hấp thụ hoàn toàn các bước sóng chiếu tới vật",
      "Vật đen tuyệt đối không có khả năng phát xạ ra bức xạ điện từ"
    ],
    "answerIndex": 3,
    "idea": "Vật đen tuyệt đối hấp thụ hoàn toàn mọi bức xạ (a = 1), và theo định luật Kirchhoff nó cũng phát xạ mạnh nhất trong các vật ở cùng nhiệt độ T.",
    "formula": "r(λ,T) / a(λ,T) = ε(λ,T) (Định luật Kirchhoff)",
    "formulaVars": "a: hệ số hấp thụ (vật đen a = 1), r: năng suất phát xạ đơn sắc",
    "quickTip": "Đừng bị chữ 'đen' lừa: vật đen tuyệt đối phát xạ CỰC ĐẠI ở nhiệt độ T > 0 K.",
    "trapNotes": [
      "Đúng: a < 1 nên r < ε",
      "Đúng theo định luật Kirchhoff",
      "Đúng theo định nghĩa vật đen tuyệt đối",
      "Sai cần chọn: vật đen tuyệt đối phát xạ mạnh nhất khi T > 0"
    ],
    "solution": "Vật đen tuyệt đối hấp thụ hoàn toàn mọi bức xạ chiếu tới và là vật phát xạ bức xạ điện từ mạnh nhất ở cùng nhiệt độ.",
    "pdfWarning": None
  },
  {
    "id": "ch06_004",
    "chapter": "Chương 6: Quang lượng tử",
    "topic": "Thuyết photon ánh sáng",
    "difficulty": "easy",
    "isRepresentative": False,
    "patternGroup": "ch06_ly_thuyet_photon",
    "question": "Gọi năng lượng của phôtôn ánh sáng đỏ, ánh sáng lục và ánh sáng tím lần lượt là ε_Đ, ε_L và ε_T thì:",
    "image": None,
    "options": [
      "ε_T > ε_L > ε_Đ",
      "ε_T > ε_Đ > ε_L",
      "ε_Đ > ε_L > ε_T",
      "ε_L > ε_T > ε_Đ"
    ],
    "answerIndex": 0,
    "idea": "Nhớ thứ tự bước sóng quang phổ: Đỏ > Lục > Tím, mà năng lượng ε = hc/λ tỉ lệ nghịch với bước sóng λ.",
    "formula": "λ_Đ > λ_L > λ_T ⇒ ε_T > ε_L > ε_Đ",
    "formulaVars": "ε = hc/λ",
    "quickTip": "Tím bước sóng ngắn nhất → năng lượng khỏe nhất (T > L > Đ).",
    "trapNotes": [
      "Đúng: ε_T > ε_L > ε_Đ",
      "Sai thứ tự Lục và Đỏ",
      "Ngược chiều hoàn toàn",
      "Sai: Lục không lớn hơn Tím"
    ],
    "solution": "Vì λ_Đ > λ_L > λ_T và ε = hc/λ nên ε_T > ε_L > ε_Đ.",
    "pdfWarning": None
  },
  {
    "id": "ch06_005",
    "chapter": "Chương 6: Quang lượng tử",
    "topic": "Hiện tượng quang điện & Công thức Einstein",
    "difficulty": "easy",
    "isRepresentative": True,
    "patternGroup": "ch06_ly_thuyet_qd",
    "question": "Giới hạn quang điện của mỗi kim loại là",
    "image": None,
    "options": [
      "Bước sóng của ánh sáng kích thích chiếu vào kim loại.",
      "Công thoát của các êlectron ở bề mặt kim loại đó",
      "Bước sóng giới hạn của ánh sáng kích thích để gây ra hiện tượng quang điện kim loại đó",
      "Hiệu điện thế hãm"
    ],
    "answerIndex": 2,
    "idea": "Giới hạn quang điện λ₀ là bước sóng lớn nhất của ánh sáng kích thích đủ để gây ra hiện tượng quang điện (λ ≤ λ₀).",
    "formula": "λ₀ = h·c / A",
    "formulaVars": "λ₀: giới hạn quang điện (m), A: công thoát (J)",
    "quickTip": "Thấy cụm 'bước sóng giới hạn... để gây ra hiện tượng quang điện' → C.",
    "trapNotes": [
      "Sai: đó là λ chiếu tới",
      "Sai: đó là đại lượng năng lượng A",
      "Đúng định nghĩa λ₀",
      "Sai: đó là U_h"
    ],
    "solution": "Giới hạn quang điện λ₀ là bước sóng giới hạn (lớn nhất) của ánh sáng kích thích để gây ra hiện tượng quang điện đối với kim loại đó.",
    "pdfWarning": None
  },
  {
    "id": "ch06_006",
    "chapter": "Chương 6: Quang lượng tử",
    "topic": "Hiện tượng quang điện & Công thức Einstein",
    "difficulty": "easy",
    "isRepresentative": False,
    "patternGroup": "ch06_ly_thuyet_qd",
    "question": "Phát biểu nào sau đây khi nói về hiện tượng quang điện là đúng?",
    "image": None,
    "options": [
      "Là hiện tượng êlectron bứt ra khỏi bề mặt tấm kim loại khi có ánh sáng thích hợp chiếu vào nó",
      "Là hiện tượng êlectron bứt ra khỏi bề mặt tấm kim loại khi tấm kim loại bị nung nóng",
      "Là hiện tượng êlectron bứt ra khỏi bề mặt tấm kim loại bị nhiễm điện do tiếp xúc với một vật nhiễm điện khác",
      "Là hiện tượng êlectron bứt ra khỏi bề mặt tấm kim loại do bất kỳ nguyên nhân nào khác"
    ],
    "answerIndex": 0,
    "idea": "Quang điện = ánh sáng (quang) làm bật electron (điện), điều kiện là ánh sáng thích hợp (λ ≤ λ₀).",
    "formula": "Điều kiện quang điện: λ ≤ λ₀",
    "formulaVars": "λ: bước sóng kích thích, λ₀: giới hạn quang điện",
    "quickTip": "Nung nóng là phát xạ nhiệt electron, không phải quang điện → chọn A.",
    "trapNotes": [
      "Đúng định nghĩa hiện tượng quang điện ngoài",
      "Sai: đây là phát xạ nhiệt electron",
      "Sai: nhiễm điện do tiếp xúc",
      "Sai"
    ],
    "solution": "Hiện tượng quang điện là hiện tượng electron bứt ra khỏi bề mặt kim loại khi có ánh sáng thích hợp chiếu vào.",
    "pdfWarning": None
  },
  {
    "id": "ch06_007",
    "chapter": "Chương 6: Quang lượng tử",
    "topic": "Hiện tượng quang điện & Công thức Einstein",
    "difficulty": "easy",
    "isRepresentative": False,
    "patternGroup": "ch06_ly_thuyet_qd",
    "question": "Trong các công thức nêu dưới đây, công thức nào là công thức của Einstein về hiện tượng quang điện ngoài:",
    "image": None,
    "options": [
      "hf = A + mv²₀max / 2",
      "hf = A + mv²₀max / 4",
      "hf = A − mv²₀max / 2",
      "hf = 2A + mv²₀max / 2"
    ],
    "answerIndex": 0,
    "idea": "Bảo toàn năng lượng: năng lượng photon (hf) = công thoát (A) + động năng cực đại (½·m·v²_0max).",
    "formula": "h·f = A + ½·m·v²₀max",
    "formulaVars": "hf: năng lượng photon, A: công thoát, m: khối lượng electron, v₀max: vận tốc ban đầu cực đại",
    "quickTip": "Động năng luôn có hệ số ½ và dấu cộng (+) → chọn A.",
    "trapNotes": [
      "Đúng công thức Einstein",
      "Sai hệ số 1/4",
      "Sai dấu trừ",
      "Sai hệ số 2A"
    ],
    "solution": "Công thức Einstein: hf = A + ½·m·v²₀max.",
    "pdfWarning": None
  },
  {
    "id": "ch06_008",
    "chapter": "Chương 6: Quang lượng tử",
    "topic": "Hiện tượng quang điện & Công thức Einstein",
    "difficulty": "medium",
    "isRepresentative": False,
    "patternGroup": "ch06_ly_thuyet_qd",
    "question": "Chiếu lần lượt các bức xạ có tần số f₁ và f₂ vào catốt của một tế bào quang điện, sau đó dùng các hiệu điện thế hãm có độ lớn lần lượt là U₁ và U₂ để triệt tiêu các dòng quang điện. Hằng số Plăng có thể tính từ biểu thức nào trong các biểu thức sau:",
    "image": None,
    "options": [
      "h = e(U₂ − U₁) / (f₂ − f₁)",
      "h = e(U₁ − U₂) / (f₂ − f₁)",
      "h = e(U₂ − U₁) / (f₁ − f₂)",
      "h = e(U₂ − U₁) / (f₂ + f₁)"
    ],
    "answerIndex": 0,
    "idea": "Viết phương trình Einstein cho 2 trường hợp: hf₁ = A + eU₁ và hf₂ = A + eU₂, rồi trừ vế theo vế để khử công thoát A.",
    "formula": "h(f₂ − f₁) = e(U₂ − U₁) ⇒ h = e(U₂ − U₁)/(f₂ − f₁)",
    "formulaVars": "e = 1,6·10⁻¹⁹ C, U₁, U₂: hiệu điện thế hãm (V), f₁, f₂: tần số (Hz)",
    "quickTip": "Tử số (U₂ − U₁) thì mẫu số cùng thứ tự (f₂ − f₁) để h > 0 → chọn A.",
    "trapNotes": [
      "Đúng: cùng thứ tự chỉ số (2 − 1)/(2 − 1)",
      "Ngược dấu (ra h âm)",
      "Ngược dấu (ra h âm)",
      "Sai mẫu số cộng"
    ],
    "solution": "Trừ 2 phương trình hf₂ = A + eU₂ và hf₁ = A + eU₁ ta được h = e(U₂ − U₁)/(f₂ − f₁).",
    "pdfWarning": None
  },
  {
    "id": "ch06_009",
    "chapter": "Chương 6: Quang lượng tử",
    "topic": "Định luật Stefan-Boltzmann & Wien (Vật đen)",
    "difficulty": "medium",
    "isRepresentative": True,
    "patternGroup": "ch06_vat_den",
    "question": "Công suất bức xạ của vật đen tuyệt đối tăng lên bao nhiêu lần nếu trong quá trình nung nóng bước sóng ứng với năng suất phát xạ cực đại dịch chuyển từ 0,7 μm đến 0,6 μm.",
    "image": None,
    "options": [
      "1,9 lần",
      "2,9 lần",
      "3,9 lần",
      "4,9 lần"
    ],
    "answerIndex": 0,
    "idea": "Kết hợp 2 định luật: Wien (T tỷ lệ nghịch λ_max) và Stefan-Boltzmann (P tỷ lệ T⁴) ⇒ P tỷ lệ nghịch λ_max⁴.",
    "formula": "P₂/P₁ = (T₂/T₁)⁴ = (λ₁/λ₂)⁴",
    "formulaVars": "λ₁ = 0,7 μm, λ₂ = 0,6 μm",
    "quickTip": "Bấm 580VN: (0.7 / 0.6)^4 = 1.852 ≈ 1,9 lần → A.",
    "trapNotes": [
      "Đúng: (0,7/0,6)⁴ ≈ 1,85 ≈ 1,9 lần",
      "Sai số",
      "Sai số",
      "Sai số"
    ],
    "solution": "Theo Wien: T₂/T₁ = λ₁/λ₂ = 0,7/0,6. Theo Stefan-Boltzmann: P₂/P₁ = (T₂/T₁)⁴ = (0,7/0,6)⁴ ≈ 1,85 ≈ 1,9 lần.",
    "pdfWarning": None
  },
  {
    "id": "ch06_010",
    "chapter": "Chương 6: Quang lượng tử",
    "topic": "Định luật Stefan-Boltzmann & Wien (Vật đen)",
    "difficulty": "easy",
    "isRepresentative": False,
    "patternGroup": "ch06_vat_den",
    "question": "Nhiệt độ tuyệt đối của vật đen tuyệt đối tăng từ 1000 K đến 3000 K. Năng suất phát xạ toàn phần của nó tăng bao nhiêu lần?",
    "image": None,
    "options": [
      "61 lần",
      "71 lần",
      "81 lần",
      "91 lần"
    ],
    "answerIndex": 2,
    "idea": "Dùng trực tiếp định luật Stefan-Boltzmann: năng suất phát xạ toàn phần R_T tỷ lệ với T⁴.",
    "formula": "R_T = σ·T⁴ ⇒ R₂/R₁ = (T₂/T₁)⁴",
    "formulaVars": "T₁ = 1000 K, T₂ = 3000 K, σ = 5,67·10⁻⁸ W/(m²·K⁴)",
    "quickTip": "T tăng 3 lần → R tăng 3⁴ = 81 lần → C.",
    "trapNotes": [
      "Sai số",
      "Sai số",
      "Đúng: 3⁴ = 81 lần",
      "Sai số"
    ],
    "solution": "R₂/R₁ = (3000/1000)⁴ = 3⁴ = 81 lần.",
    "pdfWarning": None
  },
  {
    "id": "ch06_011",
    "chapter": "Chương 6: Quang lượng tử",
    "topic": "Định luật Stefan-Boltzmann & Wien (Vật đen)",
    "difficulty": "easy",
    "isRepresentative": False,
    "patternGroup": "ch06_vat_den",
    "question": "Nhiệt độ tuyệt đối của vật đen tuyệt đối tăng từ 1000 K đến 3000 K. Bước sóng ứng với năng suất phát xạ cực đại sau thay đổi nhiệt độ bằng bao nhiêu?",
    "image": None,
    "options": [
      "0,87 μm",
      "0,97 μm",
      "1,07 μm",
      "1,17 μm"
    ],
    "answerIndex": 1,
    "idea": "Dùng định luật dịch chuyển Wien tại nhiệt độ sau T₂ = 3000 K.",
    "formula": "λ_max = b / T",
    "formulaVars": "b = 2,898·10⁻³ m·K, T = 3000 K",
    "quickTip": "Bấm 580VN: 2.898e-3 / 3000 = 9.66×10⁻⁷ m = 0,97 μm → B.",
    "trapNotes": [
      "Sai số",
      "Đúng: 0,966 μm ≈ 0,97 μm",
      "Sai số",
      "Sai số"
    ],
    "solution": "λ_max = 2,898·10⁻³ / 3000 = 0,966·10⁻⁶ m ≈ 0,97 μm.",
    "pdfWarning": None
  },
  {
    "id": "ch06_012",
    "chapter": "Chương 6: Quang lượng tử",
    "topic": "Tính giới hạn quang điện & công thoát",
    "difficulty": "easy",
    "isRepresentative": True,
    "patternGroup": "ch06_cong_thoat_gioi_han",
    "question": "Giới hạn quang điện của Ge là λ₀ = 1,88 μm. Tính năng lượng kích hoạt (năng lượng cần thiết để giải phóng một êlectron liên kết thành êlectron dẫn) của Ge?",
    "image": None,
    "options": [
      "0,66 eV",
      "6,6 eV",
      "0,77 eV",
      "7,7 eV"
    ],
    "answerIndex": 0,
    "idea": "Tính công thoát/năng lượng kích hoạt A = hc/λ₀ (J), rồi chia cho e = 1,6·10⁻¹⁹ để đổi sang eV.",
    "formula": "A = h·c / λ₀; 1 eV = 1,6·10⁻¹⁹ J",
    "formulaVars": "h = 6,625·10⁻³⁴ J·s, c = 3·10⁸ m/s, λ₀ = 1,88·10⁻⁶ m",
    "quickTip": "Nhớ nhanh mẹo: A(eV) ≈ 1,242 / λ₀(μm) = 1,242 / 1,88 = 0,66 eV → A!",
    "trapNotes": [
      "Đúng: 0,66 eV",
      "Sai bậc 10",
      "Sai số",
      "Sai bậc 10"
    ],
    "solution": "A = (6,625·10⁻³⁴ · 3·10⁸) / (1,88·10⁻⁶ · 1,6·10⁻¹⁹) ≈ 0,66 eV.",
    "pdfWarning": None
  },
  {
    "id": "ch06_013",
    "chapter": "Chương 6: Quang lượng tử",
    "topic": "Tính giới hạn quang điện & công thoát",
    "difficulty": "easy",
    "isRepresentative": False,
    "patternGroup": "ch06_cong_thoat_gioi_han",
    "question": "Một kim loại có công thoát là 2,5 eV, hằng số Plăng h = 6,625·10⁻³⁴ J·s, vận tốc ánh sáng trong chân không c = 3·10⁸ m/s. Tính giới hạn quang điện của kim loại đó:",
    "image": None,
    "options": [
      "0,4969 μm",
      "0,649 μm",
      "0,325 μm",
      "0,229 μm"
    ],
    "answerIndex": 0,
    "idea": "Đổi A = 2,5 eV ra Jun (× 1,6·10⁻¹⁹) rồi tính λ₀ = hc/A.",
    "formula": "λ₀ = h·c / A",
    "formulaVars": "A = 2,5 · 1,6·10⁻¹⁹ J = 4·10⁻¹⁹ J",
    "quickTip": "Mẹo nhanh: λ₀(μm) ≈ 1,242 / 2,5 = 0,4968 μm → A.",
    "trapNotes": [
      "Đúng: 0,4969 μm",
      "Sai số",
      "Sai số",
      "Sai số"
    ],
    "solution": "λ₀ = (6,625·10⁻³⁴ · 3·10⁸) / (2,5 · 1,6·10⁻¹⁹) = 0,4969·10⁻⁶ m = 0,4969 μm.",
    "pdfWarning": None
  },
  {
    "id": "ch06_014",
    "chapter": "Chương 6: Quang lượng tử",
    "topic": "Định luật Stefan-Boltzmann & Wien (Vật đen)",
    "difficulty": "medium",
    "isRepresentative": False,
    "patternGroup": "ch06_vat_den",
    "question": "Công suất bức xạ của vật đen tuyệt đối bằng 10⁵ kW. Diện tích bức xạ của vật đó là bao nhiêu nếu bước sóng ứng với năng suất phát xạ cực đại của nó bằng 7·10⁻⁷ m.",
    "image": None,
    "options": [
      "6,004 m²",
      "0,419 m²",
      "0,519 m²",
      "0,619 m²"
    ],
    "answerIndex": 0,
    "idea": "Từ λ_max dùng Wien tìm T = b/λ_max; sau đó dùng công thức công suất bức xạ P = σ·T⁴·S để suy ra diện tích S.",
    "formula": "T = b / λ_max; S = P / (σ·T⁴)",
    "formulaVars": "P = 10⁵ kW = 10⁸ W, b = 2,898·10⁻³ m·K, σ = 5,67·10⁻⁸ W/(m²·K⁴)",
    "quickTip": "Chú ý đổi 10⁵ kW = 10⁸ W! Bấm T = 2.898e-3/7e-7 = 4140 K; S = 1e8/(5.67e-8 * 4140^4) = 6.004 m² → A.",
    "trapNotes": [
      "Đúng: 6,004 m²",
      "Sai số",
      "Sai số",
      "Sai số"
    ],
    "solution": "T = 2,898·10⁻³ / 7·10⁻⁷ = 4140 K. S = 10⁸ / (5,67·10⁻⁸ · 4140⁴) ≈ 6,004 m².",
    "pdfWarning": None
  },
  {
    "id": "ch06_015",
    "chapter": "Chương 6: Quang lượng tử",
    "topic": "Định luật Stefan-Boltzmann & Wien (Vật đen)",
    "difficulty": "medium",
    "isRepresentative": False,
    "patternGroup": "ch06_vat_den",
    "question": "Năng lượng được gửi đi bởi 1 m² vật đen lý tưởng trong thời gian một giây bằng bao nhiêu nếu biết rằng, cực đại của bức xạ có ở bước sóng 500 nm.",
    "image": None,
    "options": [
      "43,9·10⁶ J",
      "53,9·10⁶ J",
      "63,9·10⁶ J",
      "73,9·10⁶ J"
    ],
    "answerIndex": 2,
    "idea": "Năng lượng gửi đi bởi 1 m² trong 1 s chính là năng suất phát xạ toàn phần R_T = σ·T⁴. Tìm T từ λ_max = 500 nm.",
    "formula": "T = b / λ_max; E = R_T · S · t = σ · T⁴ · 1 · 1",
    "formulaVars": "λ_max = 500 nm = 5·10⁻⁷ m, S = 1 m², t = 1 s",
    "quickTip": "Bấm 580VN: T = 2.898e-3 / 500e-9 = 5796 K; 5.67e-8 * 5796^4 = 63.99×10⁶ J → C.",
    "trapNotes": [
      "Sai số",
      "Sai số",
      "Đúng: 63,99·10⁶ J (PDF ghi 63,9·10⁶ J)",
      "Sai số"
    ],
    "solution": "T = 2,898·10⁻³ / (500·10⁻⁹) = 5796 K. E = 5,67·10⁻⁸ · 5796⁴ ≈ 63,99·10⁶ J.",
    "pdfWarning": None
  },
  {
    "id": "ch06_016",
    "chapter": "Chương 6: Quang lượng tử",
    "topic": "Hiện tượng quang điện & Công thức Einstein",
    "difficulty": "easy",
    "isRepresentative": True,
    "patternGroup": "ch06_einstein_dong_nang",
    "question": "Công thoát electron của một kim loại là A₀, giới hạn quang điện là λ₀. Khi chiếu vào bề mặt kim loại đó chùm bức xạ có bước sóng λ = λ₀/3 thì động năng ban đầu cực đại của electron quang điện bằng:",
    "image": None,
    "options": [
      "2A₀",
      "A₀/4",
      "4A₀",
      "A₀/2"
    ],
    "answerIndex": 0,
    "idea": "Biểu diễn năng lượng photon ε = hc/λ theo A₀ = hc/λ₀, rồi thay vào công thức Einstein K_max = ε − A₀.",
    "formula": "K_max = h·c/λ − A₀; với A₀ = h·c/λ₀",
    "formulaVars": "λ = λ₀/3 ⇒ hc/λ = 3·(hc/λ₀) = 3A₀",
    "quickTip": "λ giảm 3 lần → năng lượng photon tăng 3 lần (= 3A₀). Trừ đi công thoát A₀ còn lại 2A₀ → A!",
    "trapNotes": [
      "Đúng: K_max = 3A₀ − A₀ = 2A₀",
      "Sai số",
      "Sai: nhầm + thành 4A₀",
      "PDF TÔ ĐỎ NHẦM D (A₀/2) — đã kiểm chứng lại đáp án đúng là A (2A₀)"
    ],
    "solution": "Vì λ = λ₀/3 nên ε = hc/(λ₀/3) = 3A₀. Do đó W_đmax = ε − A₀ = 3A₀ − A₀ = 2A₀.",
    "pdfWarning": "[CẦN KIỂM TRA] PDF gốc tô đỏ đáp án D (A₀/2) là SAI; đáp án đúng theo công thức Einstein là A (2A₀)."
  },
  {
    "id": "ch06_017",
    "chapter": "Chương 6: Quang lượng tử",
    "topic": "Hiện tượng quang điện & Công thức Einstein",
    "difficulty": "medium",
    "isRepresentative": False,
    "patternGroup": "ch06_einstein_dong_nang",
    "question": "Giới hạn quang điện của kim loại dùng làm Catot là 0,66 μm. Tính vận tốc cực đại của e quang điện khi bứt ra khỏi Catot, biết ánh sáng chiếu vào có bước sóng là 0,5 μm:",
    "image": None,
    "options": [
      "5,6·10⁵ (m/s)",
      "6,6·10⁵ (m/s)",
      "4,6·10⁵ (m/s)",
      "7,6·10⁵ (m/s)"
    ],
    "answerIndex": 2,
    "idea": "Dùng ½·m_e·v²_max = hc(1/λ − 1/λ₀) để tính trực tiếp v_max.",
    "formula": "v_max = √[ 2·h·c·(1/λ − 1/λ₀) / m_e ]",
    "formulaVars": "λ = 0,5·10⁻⁶ m, λ₀ = 0,66·10⁻⁶ m, m_e = 9,11·10⁻³¹ kg",
    "quickTip": "Bấm 580VN: √(2 * 6.625e-34 * 3e8 * (1/0.5e-6 - 1/0.66e-6) / 9.11e-31) = 4.60×10⁵ m/s → C.",
    "trapNotes": [
      "Sai số",
      "Sai số",
      "Đúng: 4,60·10⁵ m/s",
      "Sai số"
    ],
    "solution": "½·m_e·v²_max = 6,625·10⁻³⁴·3·10⁸·(1/0,5 − 1/0,66)·10⁶ ≈ 9,64·10⁻²⁰ J ⇒ v_max ≈ 4,6·10⁵ m/s.",
    "pdfWarning": None
  },
  {
    "id": "ch06_018",
    "chapter": "Chương 6: Quang lượng tử",
    "topic": "Tính năng lượng photon",
    "difficulty": "easy",
    "isRepresentative": False,
    "patternGroup": "ch06_ly_thuyet_photon",
    "question": "Trong chân không, ánh sáng tím có bước sóng 0,4 μm. Mỗi phôtôn của ánh sáng này mang năng lượng xấp xỉ bằng:",
    "image": None,
    "options": [
      "4,97·10⁻³¹ J",
      "4,97·10⁻¹⁹ J",
      "2,49·10⁻¹⁹ J",
      "2,49·10⁻³¹ J"
    ],
    "answerIndex": 1,
    "idea": "Thay trực tiếp vào công thức năng lượng photon ε = hc/λ (nhớ đổi 0,4 μm = 0,4·10⁻⁶ m).",
    "formula": "ε = h·c / λ",
    "formulaVars": "h = 6,625·10⁻³⁴ J·s, c = 3·10⁸ m/s, λ = 0,4·10⁻⁶ m",
    "quickTip": "Năng lượng photon ánh sáng nhìn thấy luôn cỡ 10⁻¹⁹ J → loại ngay A, D (10⁻³¹ J)!",
    "trapNotes": [
      "Sai bậc 10 (10⁻³¹ J quá nhỏ)",
      "Đúng: 4,969·10⁻¹⁹ J ≈ 4,97·10⁻¹⁹ J",
      "Sai giá trị",
      "Sai bậc 10"
    ],
    "solution": "ε = (6,625·10⁻³⁴ · 3·10⁸) / (0,4·10⁻⁶) = 4,97·10⁻¹⁹ J.",
    "pdfWarning": None
  },
  {
    "id": "ch06_019",
    "chapter": "Chương 6: Quang lượng tử",
    "topic": "Điều kiện xảy ra hiện tượng quang điện",
    "difficulty": "easy",
    "isRepresentative": True,
    "patternGroup": "ch06_dieu_kien_qd",
    "question": "Công thoát của kim loại là 7,23·10⁻¹⁹ J. Nếu chiếu lần lượt vào kim loại này các bức xạ có tần số f₁ = 2,1·10¹⁵ Hz; f₂ = 1,33·10¹⁵ Hz; f₃ = 9,375·10¹⁴ Hz; f₄ = 8,45·10¹⁴ Hz và f₅ = 6,67·10¹⁴ Hz. Những bức xạ nào kể trên gây hiện tượng quang điện? Cho h = 6,625·10⁻³⁴ J·s; c = 3·10⁸ m/s:",
    "image": None,
    "options": [
      "f₁, f₃ và f₄",
      "f₂, f₃ và f₅",
      "f₁ và f₂",
      "f₄, f₃ và f₂"
    ],
    "answerIndex": 2,
    "idea": "Tìm tần số giới hạn f₀ = A/h, sau đó chọn các bức xạ có tần số f ≥ f₀.",
    "formula": "f₀ = A / h; điều kiện quang điện: f ≥ f₀",
    "formulaVars": "A = 7,23·10⁻¹⁹ J, h = 6,625·10⁻³⁴ J·s",
    "quickTip": "Bấm 7.23e-19 / 6.625e-34 = 1.091×10¹⁵ Hz → chỉ f₁ (2,1·10¹⁵) và f₂ (1,33·10¹⁵) thỏa mãn → C.",
    "trapNotes": [
      "Sai: f₃, f₄ < f₀",
      "Sai: f₃, f₅ < f₀",
      "Đúng: f₁, f₂ ≥ 1,091·10¹⁵ Hz",
      "Sai: f₃, f₄ < f₀"
    ],
    "solution": "f₀ = 7,23·10⁻¹⁹ / 6,625·10⁻³⁴ ≈ 1,091·10¹⁵ Hz. Chỉ f₁ và f₂ ≥ f₀ nên gây ra quang điện.",
    "pdfWarning": None
  },
  {
    "id": "ch06_020",
    "chapter": "Chương 6: Quang lượng tử",
    "topic": "Điều kiện xảy ra hiện tượng quang điện",
    "difficulty": "easy",
    "isRepresentative": False,
    "patternGroup": "ch06_dieu_kien_qd",
    "question": "Công thoát êlectron của kim loại là 7,64·10⁻¹⁹ J. Chiếu lần lượt vào bề mặt tấm kim loại này các bức xạ có bước sóng là λ₁ = 0,18 μm, λ₂ = 0,21 μm và λ₃ = 0,35 μm. Lấy h = 6,625·10⁻³⁴ J·s, c = 3·10⁸ m/s. Bức xạ nào gây được hiện tượng quang điện đối với kim loại đó?",
    "image": None,
    "options": [
      "Hai bức xạ (λ₁ và λ₂)",
      "Không có bức xạ nào trong ba bức xạ trên",
      "Cả ba bức xạ (λ₁, λ₂ và λ₃)",
      "Chỉ có bức xạ λ₁"
    ],
    "answerIndex": 0,
    "idea": "Tính giới hạn quang điện λ₀ = hc/A, sau đó chọn các bức xạ có bước sóng nhỏ hơn hoặc bằng λ₀ (λ ≤ λ₀).",
    "formula": "λ₀ = h·c / A; điều kiện: λ ≤ λ₀",
    "formulaVars": "A = 7,64·10⁻¹⁹ J",
    "quickTip": "Bấm (6.625e-34 * 3e8) / 7.64e-19 = 0.260 μm → λ₁ (0,18) và λ₂ (0,21) ≤ 0,260 μm → A.",
    "trapNotes": [
      "Đúng: λ₁, λ₂ ≤ 0,260 μm",
      "Sai",
      "Sai: λ₃ = 0,35 > 0,260 μm",
      "Sai: thiếu λ₂"
    ],
    "solution": "λ₀ = (6,625·10⁻³⁴ · 3·10⁸) / 7,64·10⁻¹⁹ ≈ 0,260 μm. Vì λ₁, λ₂ ≤ λ₀ nên hai bức xạ này gây quang điện.",
    "pdfWarning": None
  },
  {
    "id": "ch06_021",
    "chapter": "Chương 6: Quang lượng tử",
    "topic": "Điều kiện xảy ra hiện tượng quang điện",
    "difficulty": "easy",
    "isRepresentative": False,
    "patternGroup": "ch06_dieu_kien_qd",
    "question": "Công thoát electron của kim loại làm catôt của một tế bào quang điện là 4,5 eV. Chiếu vào catôt lần lượt các bức xạ có bước sóng λ₁ = 0,16 μm, λ₂ = 0,20 μm, λ₃ = 0,25 μm, λ₄ = 0,30 μm, λ₅ = 0,36 μm, λ₆ = 0,40 μm. Các bức xạ gây ra được hiện tượng quang điện là:",
    "image": None,
    "options": [
      "λ₁, λ₂",
      "λ₁, λ₂, λ₃",
      "λ₂, λ₃, λ₄",
      "λ₃, λ₄, λ₅"
    ],
    "answerIndex": 1,
    "idea": "Đổi A = 4,5 eV để tính λ₀ = hc/A, rồi chọn các bước sóng λ ≤ λ₀.",
    "formula": "λ₀ = h·c / A; điều kiện: λ ≤ λ₀",
    "formulaVars": "A = 4,5 eV = 4,5 · 1,6·10⁻¹⁹ J",
    "quickTip": "Mẹo: λ₀(μm) ≈ 1,242 / 4,5 = 0,276 μm → chọn λ₁ (0,16), λ₂ (0,20), λ₃ (0,25) → B.",
    "trapNotes": [
      "Sai: thiếu λ₃ = 0,25 μm",
      "Đúng: cả 3 bước sóng đều ≤ 0,276 μm",
      "Sai: λ₄ = 0,30 > 0,276 μm",
      "Sai: λ₄, λ₅ > 0,276 μm"
    ],
    "solution": "λ₀ = (6,625·10⁻³⁴ · 3·10⁸)/(4,5 · 1,6·10⁻¹⁹) ≈ 0,276 μm. Các bức xạ ≤ 0,276 μm là λ₁, λ₂, λ₃.",
    "pdfWarning": None
  },
  {
    "id": "ch06_022",
    "chapter": "Chương 6: Quang lượng tử",
    "topic": "Điều kiện xảy ra hiện tượng quang điện",
    "difficulty": "easy",
    "isRepresentative": False,
    "patternGroup": "ch06_dieu_kien_qd",
    "question": "Chiếu một chùm bức xạ đơn sắc vào một tấm kẽm có giới hạn quang điện 0,35 μm. Hiện tượng quang điện sẽ không xảy ra khi chùm bức xạ có bước sóng",
    "image": None,
    "options": [
      "0,1 μm",
      "0,2 μm",
      "0,3 μm",
      "0,4 μm"
    ],
    "answerIndex": 3,
    "idea": "Đọc kỹ chữ 'KHÔNG xảy ra': điều kiện không xảy ra quang điện là bước sóng kích thích lớn hơn giới hạn quang điện (λ > λ₀).",
    "formula": "Không quang điện ⇔ λ > λ₀",
    "formulaVars": "λ₀ = 0,35 μm",
    "quickTip": "Cẩn thận bẫy chữ 'KHÔNG'! Chỉ có 0,4 μm > 0,35 μm → D.",
    "trapNotes": [
      "0,1 ≤ 0,35 → có xảy ra",
      "0,2 ≤ 0,35 → có xảy ra",
      "0,3 ≤ 0,35 → có xảy ra",
      "Đúng: 0,4 > 0,35 → không xảy ra quang điện"
    ],
    "solution": "Hiện tượng quang điện không xảy ra khi λ > λ₀ = 0,35 μm, do đó chọn 0,4 μm.",
    "pdfWarning": None
  }
]

flashcards = [
  {
    "id": "fc_ch05_01",
    "chapter": "Chương 5: Thuyết tương đối hẹp",
    "front": "Co độ dài & Giãn thời gian & Khối lượng tương đối tính",
    "formula": "l = l₀·√(1 − v²/c²) | Δt = Δt₀ / √(1 − v²/c²) | m = m₀ / √(1 − v²/c²)",
    "units": "l₀, Δt₀, m₀: đo trong hệ gắn với vật (riêng); c = 3·10⁸ m/s",
    "confuse": "Độ dài bị CO (nhân căn); Thời gian & Khối lượng TĂNG (chia căn).",
    "tip": "Nếu v << c (như 600 m/s), tính Δl dùng xấp xỉ ½·l₀·(v/c)²!"
  },
  {
    "id": "fc_ch05_02",
    "chapter": "Chương 5: Thuyết tương đối hẹp",
    "front": "Biến đổi Lorentz thuận (từ S sang S' chuyển động vận tốc V)",
    "formula": "x' = (x − V·t) / √(1 − V²/c²) | t' = (t − V·x/c²) / √(1 − V²/c²)",
    "units": "x (m), t (s), V (m/s, mang dấu + nếu cùng chiều Ox, dấu − nếu ngược chiều)",
    "confuse": "Quên dấu âm của V khi đề cho V = -0,8c; hoặc quên đổi km → m, μs → s.",
    "tip": "Từ S' về S chỉ việc đổi dấu V thành +V."
  },
  {
    "id": "fc_ch06_01",
    "chapter": "Chương 6: Quang lượng tử",
    "front": "Năng lượng photon, Công thoát & Công thức Einstein",
    "formula": "ε = h·f = h·c/λ | A = h·c/λ₀ | h·f = A + ½·m_e·v²_0max = A + e·U_h",
    "units": "h = 6,625·10⁻³⁴ J·s; c = 3·10⁸ m/s; 1 eV = 1,6·10⁻¹⁹ J; m_e = 9,11·10⁻³¹ kg",
    "confuse": "Điều kiện quang điện: λ ≤ λ₀ nhưng f ≥ f₀ (ngược chiều nhau!).",
    "tip": "Đổi nhanh eV ↔ μm: A(eV) ≈ 1,242 / λ₀(μm)."
  },
  {
    "id": "fc_ch06_02",
    "chapter": "Chương 6: Quang lượng tử",
    "front": "Định luật Stefan-Boltzmann & Wien (Vật đen tuyệt đối)",
    "formula": "R_T = σ·T⁴ | P = σ·T⁴·S | λ_max = b / T",
    "units": "σ = 5,67·10⁻⁸ W/(m²·K⁴); b = 2,898·10⁻³ m·K; T tính bằng Kelvin (K)",
    "confuse": "Nhầm P với R_T (R_T là cho 1 m² trong 1 s; còn P = R_T · S).",
    "tip": "Tăng T gấp k lần → R_T tăng k⁴ lần, λ_max giảm k lần."
  }
]

write_js("ch05.js", "QUIZ_DATA", ch05)
write_js("ch06.js", "QUIZ_DATA", ch06)
write_js("flashcards.js", "FLASHCARDS", flashcards)
ensure_script_in_html("ch05.js")
ensure_script_in_html("ch06.js")
print("Generated ch05.js, ch06.js, flashcards.js")
