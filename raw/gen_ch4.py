import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_PATH = os.path.join(BASE_DIR, "quiz", "data", "ch04.js")
INDEX_HTML = os.path.join(BASE_DIR, "quiz", "index.html")

CH_NAME = "Chương 4: Từ trường & Cảm ứng điện từ"

QUESTIONS = [
    {
        "id": "ch04_001",
        "chapter": CH_NAME,
        "topic": "Lực Lorentz",
        "difficulty": "easy",
        "isRepresentative": False,
        "patternGroup": "ch04_lorentz_ly_thuyet",
        "question": "Khi một electron bay vào vùng từ trường theo quỹ đạo song song với các đường sức từ, thì",
        "image": None,
        "options": [
            "chuyển động của electron tiếp tục không bị thay đổi.",
            "hướng chuyển động của electron bị thay đổi.",
            "vận tốc của electron bị thay đổi.",
            "năng lượng của electron bị thay đổi."
        ],
        "answerIndex": 0,
        "idea": "Lực Lorentz F_L = |q|·v·B·sin(α). Khi bay song song với đường sức từ, α = 0° hoặc 180° ⇒ sin(α) = 0 ⇒ F_L = 0.",
        "formula": "F_L = |q|·v·B·sin(α)",
        "formulaVars": "α = 0° hoặc 180° ⇒ F_L = 0",
        "quickTip": "Song song đường sức từ → lực Lorentz bằng 0 → chuyển động thẳng đều như cũ (chọn A).",
        "trapNotes": [
            "Đúng: F_L = 0 nên chuyển động không đổi",
            "Sai: chỉ đổi hướng khi F_L ≠ 0 (bay cắt đường sức)",
            "Sai: gia tốc bằng 0 nên vận tốc không đổi",
            "Sai: lực từ không tác dụng nên năng lượng không đổi"
        ],
        "solution": "Do v⃗ song song B⃗ nên sin(v⃗, B⃗) = 0, lực Lorentz F_L = 0. Electron tiếp tục chuyển động thẳng đều không đổi.",
        "pdfWarning": None
    },
    {
        "id": "ch04_002",
        "chapter": CH_NAME,
        "topic": "Lực Lorentz",
        "difficulty": "easy",
        "isRepresentative": True,
        "patternGroup": "ch04_lorentz_ly_thuyet",
        "question": "Khi một electron bay vào vùng từ trường theo quỹ đạo vuông góc với các đường sức thì:",
        "image": None,
        "options": [
            "Chuyển động của electron tiếp tục không bị thay đổi",
            "Hướng chuyển động của electron bị thay đổi",
            "Độ lớn vận tốc của electron bị thay đổi",
            "Năng lượng của electron bị thay đổi"
        ],
        "answerIndex": 1,
        "idea": "Lực Lorentz luôn vuông góc với v⃗ nên đóng vai trò lực hướng tâm: chỉ làm đổi hướng chuyển động, không sinh công nên độ lớn vận tốc và động năng không đổi.",
        "formula": "F⃗_L = q(v⃗ × B⃗) ⊥ v⃗ ⇒ A = 0",
        "formulaVars": "ΔW_đ = A = 0 ⇒ v = const",
        "quickTip": "Lực từ KHÔNG sinh công → tốc độ & động năng KHÔNG đổi, chỉ ĐỔI HƯỚNG (chọn B).",
        "trapNotes": [
            "Sai: có lực Lorentz tác dụng nên quỹ đạo bị uốn cong thành đường tròn",
            "Đúng: F_L ⊥ v⃗ làm đổi hướng chuyển động liên tục",
            "Sai: độ lớn vận tốc (tốc độ) không đổi",
            "Sai: lực từ không sinh công nên động năng không đổi"
        ],
        "solution": "Lực Lorentz F_L = |e|vB luôn vuông góc với vận tốc v⃗, đóng vai trò lực hướng tâm làm electron chuyển động tròn đều: hướng chuyển động thay đổi, còn tốc độ và năng lượng giữ nguyên.",
        "pdfWarning": None
    },
    {
        "id": "ch04_003",
        "chapter": CH_NAME,
        "topic": "Lực Lorentz & Điện trường",
        "difficulty": "medium",
        "isRepresentative": True,
        "patternGroup": "ch04_lorentz_chieu",
        "question": "Một proton chuyển động thẳng đều trong một miền có từ trường đều và điện trường đều. Xét trong hệ tọa độ Đề-các vuông góc Oxyz, nếu proton chuyển động theo chiều dương của trục Ox và đường sức từ hướng theo chiều dương của trục Oy thì đường sức điện hướng theo chiều:",
        "image": None,
        "options": [
            "dương trục Oz",
            "âm trục Oz.",
            "dương trục Ox",
            "âm trục Ox"
        ],
        "answerIndex": 1,
        "idea": "Để proton chuyển động thẳng đều, hợp lực phải bằng 0: qE⃗ + q(v⃗ × B⃗) = 0 ⇒ E⃗ = −(v⃗ × B⃗).",
        "formula": "F⃗_điện + F⃗_L = 0 ⇒ E⃗ = −(v⃗ × B⃗)",
        "formulaVars": "v⃗ = (v, 0, 0) // +Ox; B⃗ = (0, B, 0) // +Oy; i⃗ × j⃗ = k⃗ (+Oz)",
        "quickTip": "v⃗ (+Ox) × B⃗ (+Oy) = +Oz ⇒ F_L hướng +Oz ⇒ F_điện và E⃗ (vì q > 0) phải hướng −Oz!",
        "trapNotes": [
            "Ngược dấu: +Oz là chiều của lực Lorentz F_L",
            "Đúng: E⃗ ngược chiều v⃗ × B⃗ nên hướng theo âm trục Oz",
            "Sai phương: lực điện phải ngược phương lực Lorentz (trục Oz)",
            "Sai phương: không nằm trên trục Ox"
        ],
        "solution": "Proton có q > 0. Với v⃗ theo +Ox và B⃗ theo +Oy, tích có hướng v⃗ × B⃗ hướng theo +Oz nên lực Lorentz hướng theo +Oz. Để chuyển động thẳng đều, lực điện qE⃗ phải hướng theo −Oz ⇒ E⃗ hướng theo âm trục Oz.",
        "pdfWarning": None
    },
    {
        "id": "ch04_004",
        "chapter": CH_NAME,
        "topic": "Cảm ứng điện từ",
        "difficulty": "easy",
        "isRepresentative": False,
        "patternGroup": "ch04_cam_ung_dien_tu",
        "question": "Định luật Lenz khẳng định chiều của dòng điện cảm ứng phải:",
        "image": None,
        "options": [
            "cùng chiều với dòng điện sinh ra nó.",
            "ngược chiều với dòng điện sinh ra nó.",
            "sinh ra từ trường làm tăng từ thông ban đầu.",
            "sinh ra từ trường chống lại nguyên nhân sinh ra nó."
        ],
        "answerIndex": 3,
        "idea": "Phát biểu chuẩn của định luật Lenz: dòng điện cảm ứng có chiều sao cho từ trường do nó sinh ra có tác dụng chống lại nguyên nhân sinh ra nó (sự biến thiên từ thông).",
        "formula": "e_c = −dΦ_m/dt",
        "formulaVars": "Dấu (−) biểu thị định luật Lenz",
        "quickTip": "Nhớ từ khóa kinh điển: 'chống lại nguyên nhân sinh ra nó' → chọn D.",
        "trapNotes": [
            "Sai: chỉ cùng chiều khi từ thông giảm, không phải luôn luôn",
            "Sai: chỉ ngược chiều khi từ thông tăng",
            "Sai: không phải lúc nào cũng làm tăng",
            "Đúng: phát biểu định luật Lenz"
        ],
        "solution": "Theo định luật Lenz, dòng điện cảm ứng luôn có chiều sao cho từ trường cảm ứng chống lại sự biến thiên từ thông đã sinh ra nó.",
        "pdfWarning": None
    },
    {
        "id": "ch04_005",
        "chapter": CH_NAME,
        "topic": "Tính chất của từ trường",
        "difficulty": "easy",
        "isRepresentative": True,
        "patternGroup": "ch04_duong_suc_tu",
        "question": "Phát biểu nào sau đây là đúng?",
        "image": None,
        "options": [
            "Đường sức của điện trường tĩnh là đường khép kín.",
            "Lực từ tĩnh là lực thế. Trường lực từ tĩnh là một trường thế.",
            "Các đường cảm ứng từ là những đường cong khép kín.",
            "Đường sức của điện trường xoáy xuất phát từ điện tích (+) và kết thúc ở điện tích (−)."
        ],
        "answerIndex": 2,
        "idea": "Từ trường là trường xoáy: các đường cảm ứng từ luôn là những đường cong khép kín (không có điểm đầu, điểm cuối).",
        "formula": "∮_(S) B⃗·dS⃗ = 0 (không tồn tại từ tích đơn cực)",
        "formulaVars": "—",
        "quickTip": "Điện trường tĩnh → hở (từ + sang −), trường thế. Từ trường & điện trường xoáy → khép kín!",
        "trapNotes": [
            "Sai: đường sức điện trường tĩnh hở (xuất phát từ + hoặc ∞, kết thúc ở − hoặc ∞)",
            "Sai: từ trường không phải trường thế (lưu thông ∮ H⃗·dl⃗ ≠ 0)",
            "Đúng: đường cảm ứng từ luôn khép kín",
            "Sai: đó là mô tả của điện trường tĩnh, không phải điện trường xoáy"
        ],
        "solution": "Từ trường có tính chất xoáy nên các đường cảm ứng từ luôn là những đường cong khép kín. Điện trường tĩnh mới là trường thế có đường sức hở.",
        "pdfWarning": None
    },
    {
        "id": "ch04_006",
        "chapter": CH_NAME,
        "topic": "Từ trường của dòng điện tròn",
        "difficulty": "easy",
        "isRepresentative": False,
        "patternGroup": "ch04_tu_truong_vong_day",
        "question": "Khi nói về vectơ cảm ứng từ B⃗ do dòng điện I chạy trong vòng dây dẫn tròn, bán kính R, gây ra tại điểm M trên trục vòng dây, cách tâm O một khoảng h, phát biểu nào sau đây là SAI?",
        "image": None,
        "options": [
            "Phương: là trục của vòng dây.",
            "Chiều: luôn hướng xa tâm O.",
            "Độ lớn: B = μμ₀IR² / [2(R² + h²)^(3/2)].",
            "Điểm đặt: tại điểm khảo sát M."
        ],
        "answerIndex": 1,
        "idea": "Chiều của B⃗ trên trục vòng dây tuân theo quy tắc nắm tay phải: phụ thuộc vào chiều dòng điện I (có thể hướng về tâm O hoặc ra xa tâm O).",
        "formula": "B = μμ₀IR² / [2(R² + h²)^(3/2)]",
        "formulaVars": "R: bán kính vòng dây; h: khoảng cách từ tâm O đến M trên trục",
        "quickTip": "Chiều B⃗ phụ thuộc chiều I (có thể hướng VÀO tâm nếu M ở phía bên kia) → 'luôn hướng xa tâm O' là SAI!",
        "trapNotes": [
            "Đúng: phương trùng trục vòng dây",
            "Sai cần chọn: chiều phụ thuộc chiều dòng điện theo quy tắc nắm tay phải, không luôn hướng xa O",
            "Đúng: công thức chuẩn trên trục vòng dây",
            "Đúng: vectơ B⃗ tại M có điểm đặt tại M"
        ],
        "solution": "Vectơ B⃗ tại M trên trục vòng dây có phương là trục vòng dây, điểm đặt tại M, độ lớn μμ₀IR²/[2(R²+h²)^(3/2)], còn chiều phụ thuộc chiều dòng điện I nên không thể nói luôn hướng xa tâm O.",
        "pdfWarning": None
    },
    {
        "id": "ch04_007",
        "chapter": CH_NAME,
        "topic": "Từ trường của dòng điện thẳng",
        "difficulty": "easy",
        "isRepresentative": True,
        "patternGroup": "ch04_cong_thuc_h_b",
        "question": "Công thức nào sau đây tính cường độ từ trường do dòng điện I thẳng dài vô hạn gây ra tại điểm M cách dòng điện I một khoảng R?",
        "image": None,
        "options": [
            "H = I / (2R)",
            "H = I / (2πR)",
            "H = nI",
            "H = μμ₀I / (2πR)"
        ],
        "answerIndex": 1,
        "idea": "Phân biệt cường độ từ trường H (A/m) không chứa μμ₀ và cảm ứng từ B = μμ₀H (T).",
        "formula": "H = I / (2πR)",
        "formulaVars": "I (A), R (m), H (A/m)",
        "quickTip": "Đề hỏi H (cường độ từ trường) thì KHÔNG có μμ₀! Dây thẳng có 2πR ở mẫu → H = I/(2πR).",
        "trapNotes": [
            "Nhầm sang tâm vòng dây tròn: H = I/(2R)",
            "Đúng: H của dòng điện thẳng dài vô hạn",
            "Nhầm sang ống dây dài (solenoid): H = nI",
            "Nhầm công thức của cảm ứng từ B = μμ₀I/(2πR)"
        ],
        "solution": "Cường độ từ trường của dòng điện thẳng dài vô hạn cách dây một khoảng R là H = I/(2πR). (Còn B = μμ₀H = μμ₀I/(2πR)).",
        "pdfWarning": None
    },
    {
        "id": "ch04_008",
        "chapter": CH_NAME,
        "topic": "Từ trường của dòng điện tròn",
        "difficulty": "easy",
        "isRepresentative": False,
        "patternGroup": "ch04_cong_thuc_h_b",
        "question": "Công thức nào sau đây tính cường độ từ trường do dòng điện I chạy trong vòng dây tròn bán kính R gây ra tại tâm O của vòng dây?",
        "image": None,
        "options": [
            "H = I / (2R)",
            "H = I / (2πR)",
            "H = μμ₀I / (2πR)",
            "H = μμ₀I / (2R)"
        ],
        "answerIndex": 0,
        "idea": "Tại tâm vòng dây tròn bán kính R, H = I/(2R) (không có π ở mẫu và không có μμ₀).",
        "formula": "H = I / (2R)",
        "formulaVars": "I (A), R (m), H (A/m)",
        "quickTip": "Vòng tròn tâm O: H = I/(2R) (không có π, không có μμ₀) → chọn A.",
        "trapNotes": [
            "Đúng: H tại tâm vòng dây tròn",
            "Nhầm sang dây thẳng dài vô hạn",
            "Nhầm sang B của dây thẳng dài",
            "Nhầm sang B tại tâm vòng tròn"
        ],
        "solution": "Cường độ từ trường tại tâm vòng dây tròn bán kính R là H = I/(2R).",
        "pdfWarning": None
    },
    {
        "id": "ch04_009",
        "chapter": CH_NAME,
        "topic": "Từ trường của đoạn dây dẫn thẳng",
        "difficulty": "easy",
        "isRepresentative": True,
        "patternGroup": "ch04_doan_day_thang",
        "question": "Dòng điện I chạy trên đoạn dây dẫn thẳng AB như Hình vẽ. Công thức nào sau đây tính cường độ từ trường do dòng điện này gây ra tại điểm M?",
        "image": "assets/ch04_cau09.png",
        "options": [
            "H = [I / (4πh)] · (cos θ₁ − cos θ₂)",
            "H = [I / (2πh)] · (cos θ₁ − cos θ₂)",
            "H = [μμ₀I / (4πh)] · (cos θ₁ − cos θ₂)",
            "H = [I / (2πh)] · (cos θ₁ + cos θ₂)"
        ],
        "answerIndex": 0,
        "idea": "Với θ₁ là góc trong tại A và θ₂ là góc ngoài tại B (cùng chiều I trên hình), công thức Biot–Savart–Laplace cho đoạn dây thẳng là H = [I/(4πh)]·(cos θ₁ − cos θ₂).",
        "formula": "H = [I / (4πh)] · (cos θ₁ − cos θ₂)",
        "formulaVars": "h: khoảng cách từ M đến đường thẳng AB; θ₁ góc trong tại A, θ₂ góc ngoài tại B",
        "quickTip": "Mẫu số đoạn dây luôn là 4πh (chỉ dây vô hạn mới thành 2πh), và hỏi H nên không có μμ₀ → chọn A.",
        "trapNotes": [
            "Đúng: đúng hệ số 4πh và không có μμ₀",
            "Sai mẫu số: 2πh là sai (phải là 4πh)",
            "Nhầm sang cảm ứng từ B (dư μμ₀)",
            "Sai cả mẫu số 2πh và dấu +"
        ],
        "solution": "Áp dụng định luật Biot–Savart–Laplace cho đoạn dây thẳng AB với góc trong θ₁ tại A và góc ngoài θ₂ tại B, ta được H = [I/(4πh)]·(cos θ₁ − cos θ₂).",
        "pdfWarning": None
    },
    {
        "id": "ch04_010",
        "chapter": CH_NAME,
        "topic": "Tính chất của từ trường",
        "difficulty": "easy",
        "isRepresentative": False,
        "patternGroup": "ch04_duong_suc_tu",
        "question": "Khi nói về đường cảm ứng từ, phát biểu nào sau đây là SAI?",
        "image": None,
        "options": [
            "Đường cảm ứng từ là đường mà tiếp tuyến với nó tại mỗi điểm trùng với phương của vectơ cảm ứng từ tại điểm đó.",
            "Tập hợp các đường cảm ứng từ cho ta cảm nhận trực quan về phân bố từ trường trong không gian.",
            "Độ lớn của vectơ cảm ứng từ tỉ lệ thuận với mật độ đường cảm ứng từ tại nơi khảo sát.",
            "Nơi nào các đường cảm ứng từ đồng dạng với nhau thì tại đó có từ trường đều."
        ],
        "answerIndex": 3,
        "idea": "Từ trường đều phải có các đường cảm ứng từ là những đường thẳng song song và cách đều nhau, không phải chỉ 'đồng dạng' (ví dụ các đường tròn đồng tâm quanh dây dẫn thẳng cũng đồng dạng nhưng từ trường không đều).",
        "formula": "Từ trường đều ⇔ B⃗ = const (đường sức thẳng, song song, cách đều)",
        "formulaVars": "—",
        "quickTip": "'Đồng dạng' ≠ 'song song cách đều' → D sai!",
        "trapNotes": [
            "Đúng: định nghĩa tiếp tuyến của đường sức",
            "Đúng: ý nghĩa trực quan của đường sức",
            "Đúng: nơi đường sức dày thì B lớn",
            "Sai cần chọn: từ trường đều cần đường sức thẳng, song song và cách đều"
        ],
        "solution": "Từ trường đều có vectơ B⃗ giống nhau tại mọi điểm nên các đường cảm ứng từ phải thẳng, song song và cách đều nhau. Các đường đồng dạng (như các vòng tròn đồng tâm) không tạo thành từ trường đều.",
        "pdfWarning": None
    },
    {
        "id": "ch04_011",
        "chapter": CH_NAME,
        "topic": "Từ thông",
        "difficulty": "easy",
        "isRepresentative": False,
        "patternGroup": "ch04_tu_thong",
        "question": "Gọi n⃗ là pháp vectơ đơn vị của yếu tố diện tích dS, B⃗ là vectơ cảm ứng từ tại đó, α là góc giữa n⃗ và B⃗. Biểu thức nào sau đây tính từ thông gửi qua yếu tố diện tích dS?",
        "image": None,
        "options": [
            "dΦ_m = B · dS",
            "dΦ_m = B · dS · sin α",
            "dΦ_m = B⃗ · dS · n⃗",
            "Φ_m = 0"
        ],
        "answerIndex": 2,
        "idea": "Từ thông qua yếu tố diện tích dS là tích vô hướng dΦ_m = B⃗ · dS⃗ = B⃗ · (dS · n⃗) = B · dS · cos α.",
        "formula": "dΦ_m = B⃗ · dS⃗ = B⃗ · dS · n⃗ = B · dS · cos α",
        "formulaVars": "α = (B⃗, n⃗)",
        "quickTip": "Từ thông dùng tích vô hướng (cos α), không phải sin α → chọn C.",
        "trapNotes": [
            "Thiếu cos α (chỉ đúng khi α = 0°)",
            "Sai hàm lượng giác (phải là cos α, không phải sin α)",
            "Đúng: tích vô hướng B⃗ · dS · n⃗ = B·dS·cos α",
            "Sai: chỉ bằng 0 qua mặt kín hoặc khi B⃗ ⊥ n⃗"
        ],
        "solution": "Theo định nghĩa, dΦ_m = B⃗ · dS⃗ = B⃗ · dS · n⃗ = B · dS · cos α.",
        "pdfWarning": None
    },
    {
        "id": "ch04_012",
        "chapter": CH_NAME,
        "topic": "Định lý O-G đối với từ trường",
        "difficulty": "easy",
        "isRepresentative": False,
        "patternGroup": "ch04_og_tu_truong",
        "question": "Xét một mặt kín (S) bất kì, nằm trong không gian có từ trường. Phát biểu nào sau đây là đúng?",
        "image": None,
        "options": [
            "Nếu có một đường cảm ứng từ chui vào (S) thì nó sẽ chui ra khỏi (S).",
            "Nếu trong mặt kín có nam châm thì đường cảm ứng từ chui ra khỏi (S) sẽ đi ra xa mà không chui vào (S).",
            "Từ thông gửi qua (S) sẽ khác không nếu trong mặt kín có nam châm.",
            "Từ thông gửi qua mặt kín bất kì bằng tổng các dòng điện xuyên qua mặt kín đó."
        ],
        "answerIndex": 0,
        "idea": "Định lý O-G cho từ trường: Φ_m = ∮_(S) B⃗·dS⃗ = 0 với mọi mặt kín (S), kể cả khi bên trong có nam châm. Do đường cảm ứng từ khép kín nên đường nào chui vào (S) cũng phải chui ra khỏi (S).",
        "formula": "∮_(S) B⃗ · dS⃗ = 0",
        "formulaVars": "—",
        "quickTip": "Đường cảm ứng từ khép kín → chui vào (S) thì phải chui ra (S) → chọn A.",
        "trapNotes": [
            "Đúng: đường cảm ứng từ khép kín nên vào bao nhiêu ra bấy nhiêu",
            "Sai: nam châm luôn có 2 cực N-S nên đường sức khép kín qua cả nam châm",
            "Sai: từ thông qua mặt kín luôn bằng 0",
            "Sai: nhầm với định lý Ampère (∮ H⃗·dl⃗ = ∑I_k)"
        ],
        "solution": "Do đường cảm ứng từ khép kín và Φ_m qua mọi mặt kín đều bằng 0, bất kỳ đường cảm ứng từ nào chui vào mặt kín (S) đều phải chui ra khỏi (S).",
        "pdfWarning": None
    },
    {
        "id": "ch04_013",
        "chapter": CH_NAME,
        "topic": "Tương tác giữa các dòng điện song song",
        "difficulty": "medium",
        "isRepresentative": True,
        "patternGroup": "ch04_tuong_tac_dong_dien",
        "question": "Có 3 dây dẫn thẳng song song, vuông góc với mặt phẳng hình vẽ, có dòng điện I₁, I₂, I₃ chạy qua như hình (I₁ hướng ra ngoài ⊙, I₂ hướng vào trong ⊗, I₃ nằm phía trên giữa I₁ và I₂ và hướng ra ngoài ⊙). Dòng I₁ và I₂ được giữ chặt. Dòng I₃ sẽ chuyển động:",
        "image": "assets/ch04_cau13.png",
        "options": [
            "lên trên.",
            "xuống dưới.",
            "sang phải.",
            "sang trái."
        ],
        "answerIndex": 3,
        "idea": "Hai dòng điện song song cùng chiều thì hút nhau, ngược chiều thì đẩy nhau. Tổng hợp hai lực F⃗₁₃ và F⃗₂₃ tác dụng lên I₃.",
        "formula": "Cùng chiều → Hút | Ngược chiều → Đẩy | F⃗₃ = F⃗₁₃ + F⃗₂₃",
        "formulaVars": "I₁ (⊙) hút I₃ (⊙); I₂ (⊗) đẩy I₃ (⊙)",
        "quickTip": "I₁ (bên trái) cùng chiều → hút I₃ xuống trái; I₂ (bên phải) ngược chiều → đẩy I₃ lên trái ⇒ hợp lực sang TRÁI!",
        "trapNotes": [
            "Sai: thành phần thẳng đứng triệt tiêu nhau",
            "Sai: thành phần thẳng đứng triệt tiêu nhau",
            "Sai: ngược hướng hợp lực",
            "Đúng: cả F₁₃ (hút về I₁ bên trái) và F₂₃ (đẩy ra xa I₂ sang trái) đều có thành phần hướng sang trái"
        ],
        "solution": "I₁ và I₃ cùng chiều (⊙) nên I₁ hút I₃ theo hướng về phía I₁ (xuống-trái). I₂ và I₃ ngược chiều (⊗ và ⊙) nên I₂ đẩy I₃ ra xa I₂ (lên-trái). Hai thành phần thẳng đứng triệt tiêu, hợp lực F⃗₃ hướng sang trái.",
        "pdfWarning": None
    },
    {
        "id": "ch04_014",
        "chapter": CH_NAME,
        "topic": "Định lý O-G đối với từ trường",
        "difficulty": "easy",
        "isRepresentative": False,
        "patternGroup": "ch04_og_tu_truong",
        "question": "Biểu thức nào sau đây diễn đạt định lý O – G đối với từ trường?",
        "image": None,
        "options": [
            "∮_(S) B⃗ · dS⃗ = 0",
            "∮_(S) E⃗ · dS⃗ = 0",
            "∮_(S) B⃗ · dS⃗ = ∑ q_i",
            "∮_(C) H⃗ · dl⃗ = ∑ I_k"
        ],
        "answerIndex": 0,
        "idea": "Định lý Ostrogradsky–Gauss đối với từ trường phát biểu rằng từ thông toàn phần gửi qua một mặt kín (S) bất kỳ luôn bằng 0.",
        "formula": "∮_(S) B⃗ · dS⃗ = 0",
        "formulaVars": "—",
        "quickTip": "O-G từ trường: tích phân mặt kín (S) của B⃗·dS⃗ bằng 0 → chọn A.",
        "trapNotes": [
            "Đúng: định lý O-G cho từ trường",
            "Sai: đây là điện trường (và chỉ bằng 0 khi không có điện tích bên trong)",
            "Sai: nhầm với điện thông",
            "Sai: đây là định lý Ampère về lưu thông từ trường"
        ],
        "solution": "Định lý O-G đối với từ trường: ∮_(S) B⃗ · dS⃗ = 0.",
        "pdfWarning": None
    },
    {
        "id": "ch04_015",
        "chapter": CH_NAME,
        "topic": "Định lý Ampère",
        "difficulty": "medium",
        "isRepresentative": True,
        "patternGroup": "ch04_ampere",
        "question": "Có ba dòng điện xuyên qua diện tích giới hạn chu tuyến (C) như hình (chiều lưu thông của (C) ngược chiều kim đồng hồ nhìn từ trên xuống; I₁ và I₂ hướng lên trên, I₃ hướng xuống dưới). Chọn chiều tính lưu thông là chiều mũi tên trên hình. Biểu thức nào sau đây diễn tả đúng định lý Ampère về lưu thông của vectơ cường độ từ trường?",
        "image": None,
        "options": [
            "∮_(C) H⃗ · dl⃗ = I₁ + I₂ + I₃",
            "∮_(C) H⃗ · dl⃗ = I₁ − I₂ + I₃",
            "∮_(C) H⃗ · dl⃗ = −I₁ + I₂ − I₃",
            "∮_(C) H⃗ · dl⃗ = I₁ + I₂ − I₃"
        ],
        "answerIndex": 3,
        "idea": "Áp dụng quy tắc nắm tay phải theo chiều chu tuyến (C): chiều ngón cái hướng lên là chiều dương (+). Dòng nào cùng chiều ngón cái lấy dấu (+), ngược chiều lấy dấu (−).",
        "formula": "∮_(C) H⃗ · dl⃗ = ∑ I_k (có xét dấu theo quy tắc nắm tay phải)",
        "formulaVars": "I₁, I₂ hướng lên (+); I₃ hướng xuống (−)",
        "quickTip": "Nắm tay phải theo mũi tên (C) → ngón cái chỉ LÊN (+). I₁, I₂ lên (+), I₃ xuống (−) ⇒ I₁ + I₂ − I₃!",
        "trapNotes": [
            "Sai: quên xét dấu ngược chiều của I₃",
            "Sai dấu I₂ và I₃",
            "Sai dấu I₁",
            "Đúng: I₁ + I₂ − I₃"
        ],
        "solution": "Theo quy tắc nắm tay phải thuận theo chiều mũi tên của chu tuyến (C), chiều dương của pháp tuyến hướng lên trên. I₁ và I₂ hướng lên nên mang dấu (+), I₃ hướng xuống nên mang dấu (−) ⇒ ∮ H⃗·dl⃗ = I₁ + I₂ − I₃.",
        "pdfWarning": None
    },
    {
        "id": "ch04_016",
        "chapter": CH_NAME,
        "topic": "Lực Lorentz",
        "difficulty": "easy",
        "isRepresentative": False,
        "patternGroup": "ch04_lorentz_ly_thuyet",
        "question": "Trong 3 vectơ: vận tốc hạt mang điện v⃗, cảm ứng từ B⃗ và lực Lorentz F⃗ thì:",
        "image": None,
        "options": [
            "F⃗ và v⃗ có thể hợp với nhau một góc tuỳ ý.",
            "v⃗ và B⃗ luôn vuông góc với nhau.",
            "B⃗ và F⃗ luôn vuông góc với nhau.",
            "F⃗, v⃗ và B⃗ đôi một vuông góc nhau."
        ],
        "answerIndex": 2,
        "idea": "F⃗ = q(v⃗ × B⃗) nên F⃗ luôn vuông góc với mặt phẳng chứa (v⃗, B⃗), tức F⃗ ⊥ v⃗ và F⃗ ⊥ B⃗; còn v⃗ và B⃗ có thể hợp với nhau góc bất kỳ.",
        "formula": "F⃗ = q(v⃗ × B⃗) ⇒ F⃗ ⊥ v⃗ và F⃗ ⊥ B⃗",
        "formulaVars": "—",
        "quickTip": "F⃗ luôn vuông góc cả v⃗ lẫn B⃗, còn v⃗ với B⃗ thì góc tùy ý! Vậy B⃗ và F⃗ luôn vuông góc → chọn C.",
        "trapNotes": [
            "Sai: F⃗ và v⃗ luôn vuông góc nhau",
            "Sai: v⃗ và B⃗ có thể hợp góc bất kỳ",
            "Đúng: F⃗ luôn vuông góc B⃗ (và vuông góc v⃗)",
            "Sai: không nhất thiết đôi một vuông góc vì (v⃗, B⃗) bất kỳ"
        ],
        "solution": "Từ định nghĩa tích có hướng F⃗ = q(v⃗ × B⃗), vectơ lực Lorentz F⃗ luôn vuông góc với cả v⃗ và B⃗, trong khi góc giữa v⃗ và B⃗ có thể tùy ý.",
        "pdfWarning": None
    },
    {
        "id": "ch04_017",
        "chapter": CH_NAME,
        "topic": "Chuyển động hạt mang điện trong từ trường",
        "difficulty": "easy",
        "isRepresentative": False,
        "patternGroup": "ch04_lorentz_ly_thuyet",
        "question": "Một electron bay vào trong từ trường đều, bỏ qua ảnh hưởng của trọng lực, chọn phát biểu đúng:",
        "image": None,
        "options": [
            "Quỹ đạo của electron luôn là đường tròn.",
            "Quỹ đạo của electron luôn là đường xoắn ốc.",
            "Động năng của electron sẽ tăng dần.",
            "Tốc độ của electron không đổi."
        ],
        "answerIndex": 3,
        "idea": "Lực Lorentz luôn vuông góc với vận tốc v⃗ nên công suất tức thời P = F⃗·v⃗ = 0 ⇒ động năng và tốc độ luôn không đổi bất kể góc bay vào.",
        "formula": "F⃗_L ⊥ v⃗ ⇒ A = 0 ⇒ v = const",
        "formulaVars": "—",
        "quickTip": "Bay góc nào vào từ trường đều thì tốc độ (độ lớn v) cũng KHÔNG ĐỔI → chọn D.",
        "trapNotes": [
            "Sai: chỉ là đường tròn khi v⃗ ⊥ B⃗",
            "Sai: chỉ là xoắn ốc khi 0° < α < 90° (nếu α = 0° là đường thẳng)",
            "Sai: lực từ không sinh công nên động năng không đổi",
            "Đúng: tốc độ luôn không đổi"
        ],
        "solution": "Vì lực Lorentz luôn vuông góc với vectơ vận tốc nên không sinh công, do đó động năng và tốc độ của electron không thay đổi.",
        "pdfWarning": None
    },
    {
        "id": "ch04_018",
        "chapter": CH_NAME,
        "topic": "Chuyển động tròn trong từ trường",
        "difficulty": "medium",
        "isRepresentative": True,
        "patternGroup": "ch04_ban_kinh_chu_ky",
        "question": "Một electron bay vào từ trường đều B = 10⁻⁵ T, theo hướng vuông góc với đường sức từ. Nó vạch ra một đường tròn bán kính 91 cm. Tính chu kì quay của electron.",
        "image": None,
        "options": [
            "T = 6,55 μs",
            "T = 7,14 μs",
            "T = 3,57 μs",
            "T = 91 μs"
        ],
        "answerIndex": 2,
        "idea": "Chu kỳ quay của hạt mang điện trong từ trường đều không phụ thuộc vào vận tốc hay bán kính R mà chỉ phụ thuộc m, |q|, B.",
        "formula": "T = 2πm / (|q|·B)",
        "formulaVars": "m_e = 9,1·10⁻³¹ kg; |e| = 1,6·10⁻¹⁹ C; B = 10⁻⁵ T",
        "quickTip": "R = 91 cm là dữ kiện thừa gây nhiễu! Bấm thẳng T = 2π·9,1e-31 / (1,6e-19 · 1e-5) ≈ 3,57 μs → C.",
        "trapNotes": [
            "Sai số",
            "Nhầm công thức (gấp đôi kết quả)",
            "Đúng: 3,57·10⁻⁶ s = 3,57 μs",
            "Bẫy lấy số bán kính 91"
        ],
        "solution": "T = 2πm_e / (|e|B) = 2π · 9,1·10⁻³¹ / (1,6·10⁻¹⁹ · 10⁻⁵) ≈ 3,57·10⁻⁶ s = 3,57 μs.",
        "pdfWarning": None
    },
    {
        "id": "ch04_019",
        "chapter": CH_NAME,
        "topic": "Chuyển động tròn trong từ trường",
        "difficulty": "easy",
        "isRepresentative": True,
        "patternGroup": "ch04_ban_kinh_chu_ky",
        "question": "Một electron bay vào không gian có từ trường đều có cảm ứng từ B = 10⁻⁴ T với vận tốc ban đầu v₀ = 3,2·10⁶ m/s vuông góc với vectơ cảm ứng từ, khối lượng của electron là 9,1·10⁻³¹ kg. Bán kính quỹ đạo của electron là:",
        "image": None,
        "options": [
            "R = 16 cm.",
            "R = 18,2 cm",
            "R = 15 cm.",
            "R = 17,5 cm."
        ],
        "answerIndex": 1,
        "idea": "Lực Lorentz đóng vai trò lực hướng tâm: |e|vB = mv²/R ⇒ R = mv/(|e|B).",
        "formula": "R = m·v / (|q|·B)",
        "formulaVars": "m = 9,1·10⁻³¹ kg; v = 3,2·10⁶ m/s; |e| = 1,6·10⁻¹⁹ C; B = 10⁻⁴ T",
        "quickTip": "Nhẩm nhanh: 3,2 / 1,6 = 2 ⇒ 9,1 · 2 = 18,2 cm → chọn B!",
        "trapNotes": [
            "Sai số",
            "Đúng: 0,182 m = 18,2 cm",
            "Sai số",
            "Sai số"
        ],
        "solution": "R = (9,1·10⁻³¹ · 3,2·10⁶) / (1,6·10⁻¹⁹ · 10⁻⁴) = 0,182 m = 18,2 cm.",
        "pdfWarning": None
    },
    {
        "id": "ch04_020",
        "chapter": CH_NAME,
        "topic": "Từ trường của dòng điện tròn",
        "difficulty": "easy",
        "isRepresentative": False,
        "patternGroup": "ch04_tu_truong_vong_day",
        "question": "Một khung dây tròn bán kính 10 cm, đặt trong không khí, trên đó quấn 100 vòng dây mảnh. Cường độ dòng điện qua mỗi vòng dây là 1 A. Cảm ứng từ tại tâm khung dây là:",
        "image": None,
        "options": [
            "B = 6,28·10⁻⁴ T",
            "B = 500 T",
            "B = 5 T",
            "B = 2·10⁻⁴ T"
        ],
        "answerIndex": 0,
        "idea": "Khung có N vòng dây tròn tại tâm: B = N · μ₀I / (2R).",
        "formula": "B = N · μ₀ · I / (2R)",
        "formulaVars": "N = 100; μ₀ = 4π·10⁻⁷; I = 1 A; R = 0,1 m",
        "quickTip": "B = 100 · 4π·10⁻⁷ · 1 / 0,2 = 2π·10⁻⁴ ≈ 6,28·10⁻⁴ T → chọn A.",
        "trapNotes": [
            "Đúng: 2π·10⁻⁴ ≈ 6,28·10⁻⁴ T",
            "Nhầm tính H = NI/(2R) = 500 A/m rồi gắn nhầm đơn vị T",
            "Sai bậc 10 và nhầm đơn vị",
            "Quên nhân π"
        ],
        "solution": "Đổi R = 10 cm = 0,1 m. B = 100 · 4π·10⁻⁷ · 1 / (2 · 0,1) = 2π·10⁻⁴ ≈ 6,28·10⁻⁴ T.",
        "pdfWarning": None
    },
    {
        "id": "ch04_021",
        "chapter": CH_NAME,
        "topic": "Từ trường của cung tròn",
        "difficulty": "easy",
        "isRepresentative": True,
        "patternGroup": "ch04_tu_truong_vong_day",
        "question": "Một đoạn dây dẫn mảnh được uốn thành một cung tròn bán kính R, góc ở tâm bằng 60°. Trong dây dẫn có dòng điện cường độ I chạy qua. Độ lớn của cảm ứng từ tại tâm của cung tròn là:",
        "image": None,
        "options": [
            "B = μμ₀I / (6πR)",
            "B = μμ₀I / (6R)",
            "B = μμ₀I / (12πR)",
            "B = μμ₀I / (12R)"
        ],
        "answerIndex": 3,
        "idea": "Cung tròn góc α = 60° chiếm 60°/360° = 1/6 cả vòng tròn, nên B_cung = (1/6) · B_vòng = (1/6) · μμ₀I/(2R).",
        "formula": "B = (α / 360°) · (μμ₀I / 2R)",
        "formulaVars": "α = 60° ⇒ α/360° = 1/6",
        "quickTip": "60° = 1/6 vòng tròn; nhân 1/6 với μμ₀I/(2R) được μμ₀I/(12R) → D.",
        "trapNotes": [
            "Dư π ở mẫu và sai hệ số",
            "Quên số 2 ở mẫu (2R)",
            "Dư π ở mẫu",
            "Đúng: (1/6)·μμ₀I/(2R) = μμ₀I/(12R)"
        ],
        "solution": "Cung tròn góc ở tâm 60° bằng 1/6 đường tròn, nên B = (1/6) · μμ₀I/(2R) = μμ₀I/(12R).",
        "pdfWarning": None
    },
    {
        "id": "ch04_022",
        "chapter": CH_NAME,
        "topic": "Chồng chất từ trường (Hình vuông)",
        "difficulty": "medium",
        "isRepresentative": True,
        "patternGroup": "ch04_doan_day_thang",
        "question": "Một sợi dây dẫn mảnh, được gấp thành hình vuông, cạnh a = 4 cm, đặt trong chân không. Cho dòng điện I = 10 A chạy qua sợi dây. Tính cảm ứng từ tại tâm hình vuông.",
        "image": None,
        "options": [
            "B = 0 T",
            "B = 2·10⁻⁴ T",
            "B = 1,4·10⁻⁴ T",
            "B = 2,8·10⁻⁴ T"
        ],
        "answerIndex": 3,
        "idea": "4 cạnh hình vuông tạo tại tâm 4 vectơ B⃗ cùng chiều. Mỗi cạnh có khoảng cách h = a/2 và hai góc đầu mút 45°.",
        "formula": "B = 4 · [μ₀I / (4π·(a/2))] · (cos 45° + cos 45°) = 2√2·μ₀I / (πa)",
        "formulaVars": "a = 0,04 m; I = 10 A; μ₀ = 4π·10⁻⁷",
        "quickTip": "Công thức nhanh tâm hình vuông cạnh a: B = 2√2·10⁻⁷·4I/a? Không, B = 8√2·10⁻⁷·I/a = 8√2·10⁻⁶/0,04 = 2√2·10⁻⁴ ≈ 2,8·10⁻⁴ T → D!",
        "trapNotes": [
            "Sai: 4 cạnh uốn vòng khép kín tạo B cùng chiều tại tâm, không triệt tiêu",
            "Quên nhân √2 (chỉ tính 2·10⁻⁴)",
            "Nhầm còn một nửa (√2·10⁻⁴)",
            "Đúng: 2√2·10⁻⁴ ≈ 2,83·10⁻⁴ T"
        ],
        "solution": "Mỗi cạnh cách tâm h = a/2 = 0,02 m và nhìn tâm dưới góc 90° (θ₁ = 45°, θ₂ = 135°). B₁ = 10⁻⁷·10/0,02 · (cos 45° − cos 135°) = 5·10⁻⁵·√2 T. Cả 4 cạnh cùng chiều nên B = 4B₁ = 2√2·10⁻⁴ ≈ 2,8·10⁻⁴ T.",
        "pdfWarning": None
    },
    {
        "id": "ch04_023",
        "chapter": CH_NAME,
        "topic": "Từ trường trong ống dây thẳng",
        "difficulty": "medium",
        "isRepresentative": True,
        "patternGroup": "ch04_ong_day",
        "question": "Một dây dẫn có chiều dài L = 300 m, được quấn đều thành một ống dây có chiều dài l = 80 cm, đường kính d = 20 cm. Cường độ dòng điện qua ống dây là 0,5 A. Cảm ứng từ trong lòng ống dây là:",
        "image": None,
        "options": [
            "275 μT",
            "375 μT",
            "475 μT",
            "575 μT"
        ],
        "answerIndex": 1,
        "idea": "Tìm số vòng dây N = L / (πd), suy ra mật độ vòng n = N / l, rồi thay vào B = μ₀·n·I (π ở μ₀ và π ở L/(πd) sẽ tự triệt tiêu!).",
        "formula": "B = μ₀ · (N/l) · I = μ₀ · [L / (π·d·l)] · I",
        "formulaVars": "L = 300 m; l = 0,8 m; d = 0,2 m; I = 0,5 A; μ₀ = 4π·10⁻⁷",
        "quickTip": "π triệt tiêu! B = 4·10⁻⁷ · 300 · 0,5 / (0,2 · 0,8) = 600·10⁻⁷ / 0,16 = 375·10⁻⁶ T = 375 μT → B.",
        "trapNotes": [
            "Sai số",
            "Đúng: 375 μT",
            "Sai số",
            "Sai số"
        ],
        "solution": "Số vòng N = L/(πd). Mật độ vòng n = L/(πdl). Cảm ứng từ B = 4π·10⁻⁷ · [300/(π·0,2·0,8)] · 0,5 = 375·10⁻⁶ T = 375 μT.",
        "pdfWarning": None
    },
    {
        "id": "ch04_024",
        "chapter": CH_NAME,
        "topic": "Từ thông",
        "difficulty": "medium",
        "isRepresentative": True,
        "patternGroup": "ch04_tu_thong",
        "question": "Trong từ trường đều có cường độ H = 1000 A/m, xét một diện tích phẳng S = 50 cm², sao cho các đường sức từ tạo với mặt phẳng của diện tích S một góc 30°. Tính từ thông gửi qua diện tích đó.",
        "image": None,
        "options": [
            "2,5 Wb",
            "4,3 Wb",
            "3,14·10⁻⁶ Wb",
            "5,4·10⁻⁶ Wb"
        ],
        "answerIndex": 2,
        "idea": "Chú ý 2 bẫy: (1) Đề cho H nên phải đổi B = μ₀H; (2) Đường sức hợp với MẶT PHẲNG S góc 30° ⇒ góc giữa B⃗ và pháp tuyến n⃗ là α = 90° − 30° = 60°.",
        "formula": "Φ_m = B · S · cos α = μ₀ · H · S · cos(90° − 30°)",
        "formulaVars": "μ₀ = 4π·10⁻⁷; H = 1000 A/m; S = 50·10⁻⁴ m²; α = 60°",
        "quickTip": "Hợp với mặt phẳng 30° → α = 60° (cos 60° = 0,5). Bấm: 4πe-7 · 1000 · 50e-4 · 0,5 = π·10⁻⁶ ≈ 3,14·10⁻⁶ Wb → C.",
        "trapNotes": [
            "Quên đổi S sang m² và quên nhân μ₀",
            "Dùng nhầm cos 30° và quên μ₀, quên đổi đơn vị",
            "Đúng: π·10⁻⁶ ≈ 3,14·10⁻⁶ Wb",
            "Dùng nhầm cos 30° thay vì cos 60° (√3·π·10⁻⁶ ≈ 5,44·10⁻⁶ Wb)"
        ],
        "solution": "Góc giữa B⃗ và pháp tuyến n⃗ là α = 90° − 30° = 60°. Cảm ứng từ B = μ₀H = 4π·10⁻⁷ · 1000 = 4π·10⁻⁴ T. Từ thông Φ_m = 4π·10⁻⁴ · 50·10⁻⁴ · cos 60° = π·10⁻⁶ ≈ 3,14·10⁻⁶ Wb.",
        "pdfWarning": None
    },
    {
        "id": "ch04_025",
        "chapter": CH_NAME,
        "topic": "Từ trường của đoạn dây dẫn thẳng",
        "difficulty": "medium",
        "isRepresentative": False,
        "patternGroup": "ch04_doan_day_thang",
        "question": "Dòng điện I = 10 A chạy qua đoạn dây dẫn thẳng AB đặt trong không khí như hình (θ₁ = 30° là góc trong, θ₂ = 60° là góc ngoài). Tính cường độ từ trường tại điểm M cách AB một khoảng h = 10 cm.",
        "image": None,
        "options": [
            "H = 34,2 A/m",
            "H = 10,9 A/m",
            "H = 21,8 A/m",
            "H = 2,9 A/m"
        ],
        "answerIndex": 3,
        "idea": "Áp dụng công thức đoạn dây thẳng (như Câu 9): H = [I/(4πh)]·(cos θ₁ − cos θ₂).",
        "formula": "H = [I / (4πh)] · (cos θ₁ − cos θ₂)",
        "formulaVars": "I = 10 A; h = 0,1 m; θ₁ = 30°; θ₂ = 60°",
        "quickTip": "Thay số: 10 / (4π·0,1) · (cos 30° − cos 60°) = 7,958 · 0,366 ≈ 2,9 A/m → D.",
        "trapNotes": [
            "Sai số",
            "Bẫy dùng dấu (+) thay vì dấu (−): 7,958 · (cos 30° + cos 60°) ≈ 10,9 A/m",
            "Bẫy mẫu số 2πh với dấu (+)",
            "Đúng: 2,91 A/m ≈ 2,9 A/m"
        ],
        "solution": "H = [10 / (4π · 0,1)] · (cos 30° − cos 60°) = (10 / 0,4π) · (0,866 − 0,5) ≈ 2,91 A/m.",
        "pdfWarning": None
    },
    {
        "id": "ch04_026",
        "chapter": CH_NAME,
        "topic": "Lực Lorentz & Tăng tốc hạt",
        "difficulty": "medium",
        "isRepresentative": True,
        "patternGroup": "ch04_ban_kinh_chu_ky",
        "question": "Một hạt có điện tích 3,2·10⁻¹⁹ C, khối lượng 6,67·10⁻²⁷ kg được tăng tốc bởi hiệu điện thế U = 1000 V. Sau khi tăng tốc hạt này bay vào trong từ trường đều có B = 2 T theo phương vuông góc với các đường sức từ. Tính lực Lorentz tác dụng lên hạt đó.",
        "image": None,
        "options": [
            "F = 1,98·10⁻¹³ N",
            "F = 1,75·10⁻¹³ N",
            "F = 2,25·10⁻¹³ N",
            "F = 2,55·10⁻¹³ N"
        ],
        "answerIndex": 0,
        "idea": "Bước 1: Bảo toàn năng lượng khi tăng tốc: ½mv² = |q|U ⇒ v = √(2|q|U/m). Bước 2: F_L = |q|vB.",
        "formula": "v = √(2|q|U/m) | F_L = |q|·v·B",
        "formulaVars": "|q| = 3,2·10⁻¹⁹ C; m = 6,67·10⁻²⁷ kg; U = 1000 V; B = 2 T",
        "quickTip": "F_L = |q|·B·√(2|q|U/m). Bấm 1 lèo: 3,2e-19 * 2 * √(2*3,2e-19*1000/6,67e-27) ≈ 1,98·10⁻¹³ N → A.",
        "trapNotes": [
            "Đúng: v ≈ 3,098·10⁵ m/s ⇒ F ≈ 1,98·10⁻¹³ N",
            "Sai số",
            "Sai số",
            "Sai số"
        ],
        "solution": "Vận tốc sau tăng tốc: v = √(2·3,2·10⁻¹⁹·1000 / 6,67·10⁻²⁷) ≈ 3,098·10⁵ m/s. Lực Lorentz: F = 3,2·10⁻¹⁹ · 3,098·10⁵ · 2 ≈ 1,98·10⁻¹³ N.",
        "pdfWarning": None
    },
    {
        "id": "ch04_027",
        "chapter": CH_NAME,
        "topic": "Chuyển động tròn trong từ trường",
        "difficulty": "easy",
        "isRepresentative": False,
        "patternGroup": "ch04_ban_kinh_chu_ky",
        "question": "Hai hạt có điện tích lần lượt là q₁ và q₂ biết q₁ = −4q₂, bay vào từ trường với cùng tốc độ theo phương vuông góc với đường sức từ, thì thấy rằng bán kính quỹ đạo của hai hạt tương ứng là R₁ = 2R₂. So sánh khối lượng m₁, m₂ tương ứng của hai hạt?",
        "image": None,
        "options": [
            "m₁ = 8m₂.",
            "m₁ = 2m₂.",
            "m₁ = 6m₂.",
            "m₁ = 4m₂."
        ],
        "answerIndex": 0,
        "idea": "Từ R = mv/(|q|B) ⇒ m = R·|q|·B/v. Cùng v và B nên m tỉ lệ thuận với |q|·R.",
        "formula": "R = m·v / (|q|·B) ⇒ m₁/m₂ = (|q₁|/|q₂|) · (R₁/R₂)",
        "formulaVars": "|q₁|/|q₂| = 4; R₁/R₂ = 2",
        "quickTip": "m tỉ lệ thuận |q|·R ⇒ 4 × 2 = 8 ⇒ m₁ = 8m₂ (chọn A).",
        "trapNotes": [
            "Đúng: 4 · 2 = 8",
            "Sai: chia nhầm 4/2 = 2",
            "Sai: cộng nhầm 4 + 2 = 6",
            "Sai: bỏ sót hệ số R₁ = 2R₂"
        ],
        "solution": "Do m = R·|q|·B/v với v và B như nhau nên m₁/m₂ = (|q₁|/|q₂|)·(R₁/R₂) = 4 · 2 = 8 ⇒ m₁ = 8m₂.",
        "pdfWarning": None
    },
    {
        "id": "ch04_028",
        "chapter": CH_NAME,
        "topic": "Chuyển động hạt mang điện trong từ trường",
        "difficulty": "medium",
        "isRepresentative": True,
        "patternGroup": "ch04_lorentz_chieu",
        "question": "Trong mặt phẳng hình vẽ, một electron và một hạt α khi được các điện trường tăng tốc bay vào trong từ trường đều theo phương vuông góc với các đường sức từ. Đường sức từ hướng từ sau ra trước mặt phẳng hình vẽ. Coi rằng, vận tốc của các hạt đó sau khi được tăng tốc là bằng nhau. Quỹ đạo:",
        "image": "assets/ch04_cau28.png",
        "options": [
            "(1) là của e và (2) của hạt α",
            "(1) là của hạt α và (3) là của e",
            "(2) là của e và (4) của hạt α.",
            "(2) là của e và (3) của hạt α"
        ],
        "answerIndex": 2,
        "idea": "Xét dấu điện tích để xác định chiều uốn cong (quy tắc bàn tay trái hoặc v⃗ × B⃗), và xét R = mv/(|q|B) để so sánh bán kính: hạt α nặng hơn nhiều nên R lớn hơn hẳn electron.",
        "formula": "F⃗_L = q(v⃗ × B⃗) | R = mv / (|q|B)",
        "formulaVars": "v⃗ sang phải, B⃗ ra ngoài (⊙); m_α/q_α ≫ m_e/|e|",
        "quickTip": "Hạt α (+) bị kéo XUỐNG và R LỚN → (4); electron (−) bị kéo LÊN và R NHỎ → (2). Chọn C!",
        "trapNotes": [
            "Sai: cả (1) và (2) đều hướng lên (cùng dấu điện tích)",
            "Sai chiều quay và bán kính",
            "Đúng: (2) bán kính nhỏ hướng lên là e; (4) bán kính lớn hướng xuống là α",
            "Sai bán kính của hạt α: α nặng hơn e rất nhiều nên R phải lớn hơn"
        ],
        "solution": "Với v⃗ sang phải và B⃗ hướng ra ngoài (⊙), tích có hướng v⃗ × B⃗ hướng xuống dưới: hạt α (q > 0) lệch xuống dưới, electron (q < 0) lệch lên trên. Vì cùng v và B mà m_α/q_α lớn hơn m_e/|e| hàng nghìn lần nên R_α > R_e. Do đó (2) là của e và (4) là của hạt α.",
        "pdfWarning": None
    },
    {
        "id": "ch04_029",
        "chapter": CH_NAME,
        "topic": "Chồng chất từ trường (2 dây song song)",
        "difficulty": "easy",
        "isRepresentative": False,
        "patternGroup": "ch04_hai_day_song_song",
        "question": "Hai dây dẫn dài, đặt song song trong không khí, cách nhau d = 20 cm, có dòng điện cùng chiều cường độ I = 2 A chạy qua. Cảm ứng từ tại điểm M cách đều mỗi dây 10 cm là bao nhiêu:",
        "image": None,
        "options": [
            "0 (T)",
            "10⁻⁶ (T)",
            "2·10⁻⁶ (T)",
            "3·10⁻⁶ (T)"
        ],
        "answerIndex": 0,
        "idea": "r₁ = r₂ = 10 cm và d = 20 cm ⇒ M là trung điểm đoạn nối 2 dây. Hai dòng cùng chiều có I₁ = I₂ nên B⃗₁ và B⃗₂ tại trung điểm ngược chiều và bằng độ lớn ⇒ triệt tiêu.",
        "formula": "B₁ = B₂ = 2·10⁻⁷·I/r | B = |B₁ − B₂|",
        "formulaVars": "d = 20 cm; r₁ = r₂ = 10 cm = d/2",
        "quickTip": "2 dây CÙNG CHIỀU, cùng I → tại TRUNG ĐIỂM luôn có B = 0 T!",
        "trapNotes": [
            "Đúng: B₁ = B₂ và ngược chiều nên B = 0",
            "Sai số",
            "Tính 1 dây rồi quên dây kia",
            "Sai số"
        ],
        "solution": "Vì r₁ + r₂ = 10 + 10 = 20 cm = d nên M là trung điểm nối hai dây. Do hai dòng cùng chiều và cường độ bằng nhau, B⃗₁ và B⃗₂ cùng độ lớn nhưng ngược chiều ⇒ B_M = 0 T.",
        "pdfWarning": None
    },
    {
        "id": "ch04_030",
        "chapter": CH_NAME,
        "topic": "Chồng chất từ trường (2 dây song song)",
        "difficulty": "medium",
        "isRepresentative": True,
        "patternGroup": "ch04_hai_day_song_song",
        "question": "Hai dây dẫn dài, đặt song song trong không khí, cách nhau d = 20 cm, có dòng điện cùng chiều cường độ I = 2 A chạy qua. Cảm ứng từ tại điểm N cách đều mỗi dây 20 cm là bao nhiêu:",
        "image": None,
        "options": [
            "1,46·10⁻⁶ (T)",
            "2,46·10⁻⁶ (T)",
            "3,46·10⁻⁶ (T)",
            "4,46·10⁻⁶ (T)"
        ],
        "answerIndex": 2,
        "idea": "d = r₁ = r₂ = 20 cm tạo thành tam giác đều. B₁ = B₂ = 2·10⁻⁷·I/r; góc giữa B⃗₁ và B⃗₂ bằng 60° (vì 2 dòng cùng chiều).",
        "formula": "B₁ = B₂ = 2·10⁻⁷·I/r | B = 2·B₁·cos(30°) = B₁√3",
        "formulaVars": "I = 2 A; r = 0,2 m ⇒ B₁ = 2·10⁻⁶ T",
        "quickTip": "Tam giác đều + cùng chiều ⇒ góc giữa B⃗₁, B⃗₂ là 60° ⇒ B = B₁√3 = 2·10⁻⁶ · √3 ≈ 3,46·10⁻⁶ T → C.",
        "trapNotes": [
            "Sai số",
            "Sai số",
            "Đúng: 2√3·10⁻⁶ ≈ 3,46·10⁻⁶ T",
            "Sai số"
        ],
        "solution": "Tại N, r₁ = r₂ = d = 0,2 m (tam giác đều). B₁ = B₂ = 2·10⁻⁷·2/0,2 = 2·10⁻⁶ T. Do 2 dòng cùng chiều nên góc giữa B⃗₁ và B⃗₂ là 60° ⇒ B = 2·B₁·cos(30°) = 2√3·10⁻⁶ ≈ 3,46·10⁻⁶ T.",
        "pdfWarning": None
    },
    {
        "id": "ch04_031",
        "chapter": CH_NAME,
        "topic": "Từ thông biến thiên",
        "difficulty": "medium",
        "isRepresentative": True,
        "patternGroup": "ch04_cam_ung_dien_tu",
        "question": "Khung dây hình chữ nhật có diện tích S = 100 cm² quay đều trong từ trường B = 0,1 T với tốc độ 5 vòng/giây. Trục quay của khung dây vuông góc với các đường sức từ. Xác định từ thông gửi qua khung dây ở thời điểm t bất kì. Biết rằng, lúc t = 0 pháp tuyến n⃗ của khung dây song song và cùng chiều với vectơ cảm ứng từ B⃗.",
        "image": None,
        "options": [
            "Φ_m(t) = 10·sin(10πt + π/2) Wb",
            "Φ_m(t) = 10·sin(10πt) Wb",
            "Φ_m(t) = 10⁻³·sin(10πt + π/2) Wb",
            "Φ_m(t) = 0,1·sin(10πt) Wb"
        ],
        "answerIndex": 2,
        "idea": "Φ_m(t) = B·S·cos(ωt + φ₀) với ω = 2πf, lúc t = 0 thì α₀ = 0° ⇒ Φ_m(t) = B·S·cos(ωt) = B·S·sin(ωt + π/2).",
        "formula": "Φ_m(t) = B·S·cos(ωt) = B·S·sin(ωt + π/2)",
        "formulaVars": "S = 10⁻² m²; B = 0,1 T ⇒ BS = 10⁻³ Wb; ω = 2π·5 = 10π rad/s",
        "quickTip": "BS = 0,1 · 10⁻² = 10⁻³ Wb; t = 0 từ thông cực đại (cos 0 = 1 = sin π/2) → chọn C!",
        "trapNotes": [
            "Sai biên độ 10 Wb (quên đổi cm² sang m² và nhân B)",
            "Sai cả biên độ lẫn pha ban đầu",
            "Đúng: 10⁻³·sin(10πt + π/2) Wb",
            "Sai biên độ và pha ban đầu"
        ],
        "solution": "Đổi S = 100 cm² = 10⁻² m². Biên độ từ thông Φ₀ = B·S = 0,1 · 10⁻² = 10⁻³ Wb. Tần số góc ω = 2π·5 = 10π rad/s. Lúc t = 0, n⃗ ↑↑ B⃗ nên Φ_m(t) = 10⁻³·cos(10πt) = 10⁻³·sin(10πt + π/2) Wb.",
        "pdfWarning": None
    },
    {
        "id": "ch04_032",
        "chapter": CH_NAME,
        "topic": "Chuyển động tròn trong từ trường",
        "difficulty": "medium",
        "isRepresentative": False,
        "patternGroup": "ch04_ban_kinh_chu_ky",
        "question": "Một proton (m = 1,67·10⁻²⁷ kg) bay vào từ trường đều B = 10⁻⁴ T, theo hướng vuông góc với đường sức từ. Nó vạch ra một đường tròn, bán kính 167 cm. Tính động năng của proton.",
        "image": None,
        "options": [
            "4·10⁻¹⁶ J",
            "8·10⁻¹⁶ J",
            "16·10⁻¹⁶ J",
            "2,14·10⁻¹⁹ J"
        ],
        "answerIndex": 3,
        "idea": "Từ R = mv/(qB) ⇒ v = qBR/m, sau đó tính động năng W_đ = ½mv² = (qBR)²/(2m).",
        "formula": "W_đ = (q·B·R)² / (2m)",
        "formulaVars": "q = 1,6·10⁻¹⁹ C; B = 10⁻⁴ T; R = 1,67 m; m = 1,67·10⁻²⁷ kg",
        "quickTip": "Chú ý R = 1,67 m triệt tiêu với m = 1,67·10⁻²⁷! v = 1,6·10⁴ m/s ⇒ W_đ = 0,5·1,67e-27·(1,6e4)² ≈ 2,14·10⁻¹⁹ J → D.",
        "trapNotes": [
            "Sai bậc 10",
            "Sai bậc 10",
            "Sai bậc 10",
            "Đúng: 2,1376·10⁻¹⁹ J ≈ 2,14·10⁻¹⁹ J"
        ],
        "solution": "Đổi R = 167 cm = 1,67 m. Vận tốc v = qBR/m = 1,6·10⁻¹⁹ · 10⁻⁴ · 1,67 / (1,67·10⁻²⁷) = 1,6·10⁴ m/s. Động năng W_đ = ½·1,67·10⁻²⁷·(1,6·10⁴)² ≈ 2,14·10⁻¹⁹ J.",
        "pdfWarning": None
    },
    {
        "id": "ch04_033",
        "chapter": CH_NAME,
        "topic": "Chồng chất từ trường (2 dây song song)",
        "difficulty": "medium",
        "isRepresentative": False,
        "patternGroup": "ch04_hai_day_song_song",
        "question": "Hai dây dẫn thẳng dài vô hạn đặt cách nhau một khoảng d = 10 cm trong không khí, có dòng điện I₁ = I₂ = 10 A cùng chiều chạy qua. Tính cảm ứng từ tại điểm M cách hai dây lần lượt là 8 cm và 6 cm.",
        "image": None,
        "options": [
            "33,1·10⁻⁵ T",
            "13,2·10⁻⁵ T",
            "4,2·10⁻⁵ T",
            "2,5·10⁻⁵ T"
        ],
        "answerIndex": 2,
        "idea": "Nhận thấy 6² + 8² = 10² ⇒ tam giác tạo bởi 2 dây và M vuông tại M ⇒ B⃗₁ ⊥ B⃗₂ ⇒ B = √(B₁² + B₂²).",
        "formula": "B₁ = 2·10⁻⁷·I₁/r₁ | B₂ = 2·10⁻⁷·I₂/r₂ | B = √(B₁² + B₂²)",
        "formulaVars": "r₁ = 0,08 m; r₂ = 0,06 m; d = 0,10 m ⇒ B⃗₁ ⊥ B⃗₂",
        "quickTip": "6-8-10 là tam giác vuông ⇒ B₁ = 2,5·10⁻⁵ T, B₂ = 3,33·10⁻⁵ T ⇒ B = √(2,5² + 3,33²)·10⁻⁵ ≈ 4,2·10⁻⁵ T → C.",
        "trapNotes": [
            "Sai số",
            "Sai số",
            "Đúng: 4,17·10⁻⁵ T ≈ 4,2·10⁻⁵ T",
            "Mới chỉ là giá trị của B₁"
        ],
        "solution": "Vì 6² + 8² = 10² nên B⃗₁ ⊥ B⃗₂. Ta có B₁ = 2·10⁻⁷·10/0,08 = 2,5·10⁻⁵ T; B₂ = 2·10⁻⁷·10/0,06 ≈ 3,33·10⁻⁵ T. Tổng hợp: B = √(B₁² + B₂²) ≈ 4,17·10⁻⁵ T ≈ 4,2·10⁻⁵ T.",
        "pdfWarning": None
    },
    {
        "id": "ch04_034",
        "chapter": CH_NAME,
        "topic": "Chồng chất từ trường (Dây gấp khúc)",
        "difficulty": "hard",
        "isRepresentative": True,
        "patternGroup": "ch04_doan_day_thang",
        "question": "Cho dây dẫn thẳng rất dài, bị bẻ gấp khúc 45° như hình, có dòng điện I = 10 A chạy qua. Biết AM = BM = 5 cm. Tính độ lớn của vectơ cảm ứng từ tại điểm M.",
        "image": "assets/ch04_cau34.png",
        "options": [
            "4·10⁻⁵ T",
            "4,8·10⁻⁵ T",
            "6·10⁻⁵ T",
            "2·10⁻⁵ T"
        ],
        "answerIndex": 2,
        "idea": "Chia dây thành 3 phần: đoạn 1 kéo dài đi qua M nên B₁ = 0; đoạn AB (tam giác AMB vuông cân tại M) cho B₂ đi vào ⊗; nửa đường thẳng từ B sang phải cho B₃ cũng đi vào ⊗ ⇒ B_M = B₂ + B₃.",
        "formula": "B_nửa_dây = 10⁻⁷·I/h | B_đoạn = [10⁻⁷·I/h]·(cos θ₁ − cos θ₂)",
        "formulaVars": "AM = BM = 0,05 m; h₂ = 0,05/√2 m; h₃ = 0,05 m",
        "quickTip": "B₁ = 0; B₂ = 4·10⁻⁵ T (⊗); B₃ = 2·10⁻⁵ T (⊗) ⇒ cộng lại ra 6·10⁻⁵ T → C!",
        "trapNotes": [
            "Quên cộng B₃ (chỉ tính đoạn AB)",
            "Sai khoảng cách h₂ hoặc trừ nhầm",
            "Đúng: B₂ + B₃ = 4·10⁻⁵ + 2·10⁻⁵ = 6·10⁻⁵ T",
            "Chỉ tính mỗi B₃ (nửa đường thẳng từ B)"
        ],
        "solution": "Đoạn 1 đi thẳng hướng vào M nên B₁ = 0. Đoạn AB có h₂ = 5/√2 cm = 0,05/√2 m, θ₁ = 45°, θ₂ = 135° ⇒ B₂ = 10⁻⁷·10/(0,05/√2)·√2 = 4·10⁻⁵ T (⊗). Đoạn 3 từ B sang phải có h₃ = 0,05 m, θ₁ = 90°, θ₂ = 180° ⇒ B₃ = 10⁻⁷·10/0,05·1 = 2·10⁻⁵ T (⊗). Tổng: B_M = 4·10⁻⁵ + 2·10⁻⁵ = 6·10⁻⁵ T.",
        "pdfWarning": None
    },
    {
        "id": "ch04_035",
        "chapter": CH_NAME,
        "topic": "Chồng chất từ trường (Dây thẳng + Vòng tròn)",
        "difficulty": "medium",
        "isRepresentative": True,
        "patternGroup": "ch04_tu_truong_vong_day",
        "question": "Cho dòng điện I = 10 A chạy qua dây dẫn thẳng dài và qua vòng dây tròn như hình. Biết bán kính vòng tròn là 2 cm và hệ thống đặt trong không khí. Tính cảm ứng từ tại tâm O của vòng tròn.",
        "image": "assets/ch04_cau35.png",
        "options": [
            "B = 10⁻⁴ T",
            "B = 3,14·10⁻⁴ T",
            "B = 2,14·10⁻⁴ T",
            "B = 4,14·10⁻⁴ T"
        ],
        "answerIndex": 2,
        "idea": "Dây thẳng (sang phải, nằm dưới O) gây ra tại O vectơ B⃗₁ hướng RA (⊙); vòng tròn (cùng chiều kim đồng hồ) gây ra tại O vectơ B⃗₂ hướng VÀO (⊗) ⇒ hai vectơ ngược chiều nên B_O = |B₂ − B₁|.",
        "formula": "B₁ = 2·10⁻⁷·I/R | B₂ = 2π·10⁻⁷·I/R | B_O = |B₂ − B₁|",
        "formulaVars": "I = 10 A; R = 0,02 m",
        "quickTip": "Ngược chiều nên TRỪ nhau: (π − 1)·10⁻⁴ = 2,14·10⁻⁴ T → C! (Nếu cùng chiều mới ra 4,14·10⁻⁴ T).",
        "trapNotes": [
            "Chỉ mới tính B₁ của dây thẳng",
            "Chỉ mới tính B₂ của vòng tròn",
            "Đúng: 3,14·10⁻⁴ − 1,00·10⁻⁴ = 2,14·10⁻⁴ T",
            "Bẫy cộng nhầm B₁ + B₂ (3,14 + 1 = 4,14)"
        ],
        "solution": "Dây thẳng cách O một đoạn R = 0,02 m gây ra B₁ = 2·10⁻⁷·10/0,02 = 10⁻⁴ T (hướng ra ⊙). Vòng tròn bán kính R gây ra B₂ = 2π·10⁻⁷·10/0,02 = 3,14·10⁻⁴ T (hướng vào ⊗). Vì ngược chiều nên B_O = 3,14·10⁻⁴ − 10⁻⁴ = 2,14·10⁻⁴ T.",
        "pdfWarning": None
    },
    {
        "id": "ch04_036",
        "chapter": CH_NAME,
        "topic": "Từ trường của cung tròn",
        "difficulty": "easy",
        "isRepresentative": True,
        "patternGroup": "ch04_tu_truong_vong_day",
        "question": "Một dây dẫn rất dài, đặt trong không khí, có dòng điện I = 10 A chạy qua. Sợi dây được uốn làm 3 phần như hình vẽ. Tính cảm ứng từ tại tâm O của cung tròn. Biết bán kính cung tròn là 5 cm.",
        "image": "assets/ch04_cau36.png",
        "options": [
            "B = 0 T",
            "B = 5·10⁻⁶ T",
            "B = 1,26·10⁻⁴ T",
            "B = 3,14·10⁻⁵ T"
        ],
        "answerIndex": 3,
        "idea": "Hai đoạn thẳng có đường kéo dài đi qua tâm O nên không gây ra từ trường tại O (B₁ = B₃ = 0). Chỉ còn cung 1/4 vòng tròn gây ra từ trường tại O.",
        "formula": "B = (1/4) · (μ₀I / 2R)",
        "formulaVars": "I = 10 A; R = 0,05 m; μ₀ = 4π·10⁻⁷",
        "quickTip": "Hai đầu thẳng chĩa thẳng vào O → bỏ! Còn 1/4 vòng tròn: (1/4)·2π·10⁻⁷·10/0,05 = π·10⁻⁵ ≈ 3,14·10⁻⁵ T → D.",
        "trapNotes": [
            "Sai",
            "Sai số",
            "Quên chia 4 (tính cho cả vòng tròn)",
            "Đúng: π·10⁻⁵ ≈ 3,14·10⁻⁵ T"
        ],
        "solution": "Hai đoạn dây thẳng có phương đi qua tâm O nên B₁ = B₃ = 0. Cung tròn 90° (1/4 vòng) gây ra tại O cảm ứng từ B = (1/4)·(4π·10⁻⁷·10)/(2·0,05) = π·10⁻⁵ ≈ 3,14·10⁻⁵ T.",
        "pdfWarning": None
    },
    {
        "id": "ch04_037",
        "chapter": CH_NAME,
        "topic": "Chuyển động tròn trong từ trường",
        "difficulty": "medium",
        "isRepresentative": False,
        "patternGroup": "ch04_ban_kinh_chu_ky",
        "question": "Hạt α có động năng 500 eV bay theo hướng vuông góc với đường sức của một từ trường đều có cảm ứng từ 0,01 T. Tính bán kính quỹ đạo của hạt α. Biết khối lượng hạt α là m = 6,6·10⁻²⁷ kg.",
        "image": None,
        "options": [
            "R = 32 m",
            "R = 32 cm",
            "R = 16 cm",
            "R = 16 m."
        ],
        "answerIndex": 1,
        "idea": "Liên hệ động năng và động lượng: p = √(2mK) với K (J) = 500 · 1,6·10⁻¹⁹ J; điện tích hạt α là q = 2e = 3,2·10⁻¹⁹ C. Sau đó tính R = p/(qB).",
        "formula": "R = √(2mK) / (q·B)",
        "formulaVars": "m = 6,6·10⁻²⁷ kg; K = 500·1,6·10⁻¹⁹ J; q = 2e = 3,2·10⁻¹⁹ C; B = 0,01 T",
        "quickTip": "Hạt α nhớ q = 2e! R = √(2·6,6e-27·500·1,6e-19) / (3,2e-19·0,01) ≈ 0,321 m = 32 cm → B.",
        "trapNotes": [
            "Sai đơn vị (m vs cm)",
            "Đúng: 0,321 m ≈ 32 cm",
            "Sai số (nhầm q hoặc hệ số 2)",
            "Sai cả số lẫn đơn vị"
        ],
        "solution": "Đổi K = 500 · 1,6·10⁻¹⁹ = 8·10⁻¹⁷ J; q_α = 2e = 3,2·10⁻¹⁹ C. Bán kính R = √(2·6,6·10⁻²⁷·8·10⁻¹⁷) / (3,2·10⁻¹⁹·0,01) ≈ 0,321 m ≈ 32 cm.",
        "pdfWarning": None
    },
    {
        "id": "ch04_038",
        "chapter": CH_NAME,
        "topic": "Chuyển động tròn trong từ trường",
        "difficulty": "easy",
        "isRepresentative": False,
        "patternGroup": "ch04_ban_kinh_chu_ky",
        "question": "Một electron bay vào từ trường đều có phương vuông góc với các đường sức từ với vận tốc 10⁷ m/s. Biết rằng electron chuyển động trong từ trường theo một đường tròn bán kính 1 cm, cho khối lượng của electron m_e = 9,1·10⁻³¹ kg, điện tích của electron e = 1,6·10⁻¹⁹ C. Cảm ứng từ của từ trường có giá trị nào sau đây:",
        "image": None,
        "options": [
            "B = 5,68·10⁻³ T",
            "B = 6,68·10⁻³ T",
            "B = 7,68·10⁻³ T",
            "B = 8,68·10⁻³ T"
        ],
        "answerIndex": 0,
        "idea": "Từ công thức bán kính R = mv/(|e|B) ⇒ rút ra B = mv/(|e|R).",
        "formula": "B = m_e · v / (|e| · R)",
        "formulaVars": "m_e = 9,1·10⁻³¹ kg; v = 10⁷ m/s; |e| = 1,6·10⁻¹⁹ C; R = 0,01 m",
        "quickTip": "Nhẩm: 9,1 / 1,6 ≈ 5,6875 ⇒ B = 5,68·10⁻³ T → chọn A.",
        "trapNotes": [
            "Đúng: 5,6875·10⁻³ T ≈ 5,68·10⁻³ T",
            "Sai số",
            "Sai số",
            "Sai số"
        ],
        "solution": "Đổi R = 1 cm = 0,01 m. B = (9,1·10⁻³¹ · 10⁷) / (1,6·10⁻¹⁹ · 0,01) ≈ 5,68·10⁻³ T.",
        "pdfWarning": None
    },
    {
        "id": "ch04_039",
        "chapter": CH_NAME,
        "topic": "Tương tác giữa các dòng điện song song",
        "difficulty": "easy",
        "isRepresentative": False,
        "patternGroup": "ch04_tuong_tac_dong_dien",
        "question": "Hai dòng điện song song và cùng chiều dài, các cường độ điện là I₁, I₂ cách nhau một đoạn l. Lực từ tác dụng lên một đơn vị chiều dài (1 m) của mỗi dây có biểu thức nào sau đây:",
        "image": None,
        "options": [
            "4·10⁻⁷ · I₁ / l",
            "4·10⁻⁷ · I₂ / l",
            "2·10⁻⁷ · I₁I₂ / l",
            "2·10⁻⁷ · I₁I₂l"
        ],
        "answerIndex": 2,
        "idea": "Lực tương tác trên 1 đơn vị chiều dài giữa 2 dòng điện thẳng song song trong chân không: f = μ₀I₁I₂/(2πl) = 2·10⁻⁷·I₁I₂/l.",
        "formula": "F / L = μ₀·I₁·I₂ / (2π·l) = 2·10⁻⁷ · I₁·I₂ / l",
        "formulaVars": "μ₀/(2π) = 2·10⁻⁷; l là khoảng cách giữa 2 dây",
        "quickTip": "Phải có tích I₁·I₂ trên tử và khoảng cách l dưới mẫu, hệ số 2·10⁻⁷ → chọn C.",
        "trapNotes": [
            "Thiếu I₂ và sai hệ số 4·10⁻⁷",
            "Thiếu I₁ và sai hệ số 4·10⁻⁷",
            "Đúng: 2·10⁻⁷·I₁I₂/l",
            "Sai: l phải ở dưới mẫu, không phải trên tử"
        ],
        "solution": "Trong chân không, lực từ tác dụng lên 1 m chiều dài mỗi dây là f = μ₀I₁I₂/(2πl) = 2·10⁻⁷·I₁I₂/l.",
        "pdfWarning": None
    },
    {
        "id": "ch04_040",
        "chapter": CH_NAME,
        "topic": "Suất điện động cảm ứng",
        "difficulty": "medium",
        "isRepresentative": True,
        "patternGroup": "ch04_cam_ung_dien_tu",
        "question": "Một khung dây tròn đường kính 20 cm, được quấn bởi 200 vòng dây đồng rất mảnh. Khung dây được đặt trong một từ trường đều có đường sức từ vuông góc với mặt phẳng vòng dây, nhưng độ lớn của cảm ứng từ biến thiên theo thời gian: B = 0,02t + 0,005t² (các đơn vị đo trong hệ SI). Suất điện động cảm ứng trên cuộn dây vào lúc t = 8 s có độ lớn là:",
        "image": None,
        "options": [
            "0,628 V",
            "2,512 V",
            "0,125 V",
            "0,502 V"
        ],
        "answerIndex": 0,
        "idea": "Đường kính 20 cm ⇒ R = 0,1 m, S = πR². Suất điện động cảm ứng |e_c| = N · S · |dB/dt|.",
        "formula": "|e_c| = N · πR² · |dB/dt|",
        "formulaVars": "N = 200; R = 0,1 m ⇒ S = 0,01π m²; dB/dt = 0,02 + 0,01t",
        "quickTip": "Tại t = 8 s: dB/dt = 0,02 + 0,08 = 0,1 T/s. |e_c| = 200 · 0,01π · 0,1 = 0,2π ≈ 0,628 V → A.",
        "trapNotes": [
            "Đúng: 0,2π ≈ 0,628 V",
            "Bẫy lấy R = 20 cm (đường kính) thay vì 10 cm → gấp 4 lần",
            "Sai số",
            "Sai số"
        ],
        "solution": "Bán kính R = d/2 = 0,1 m ⇒ S = π(0,1)² = 0,01π m². Đạo hàm dB/dt = 0,02 + 0,01t; tại t = 8 s thì dB/dt = 0,10 T/s. Vậy |e_c| = 200 · 0,01π · 0,10 = 0,2π ≈ 0,628 V.",
        "pdfWarning": None
    },
    {
        "id": "ch04_041",
        "chapter": CH_NAME,
        "topic": "Chuyển động tròn trong từ trường",
        "difficulty": "medium",
        "isRepresentative": False,
        "patternGroup": "ch04_ban_kinh_chu_ky",
        "question": "Một proton (m = 1,67·10⁻²⁷ kg) bay vào từ trường đều B = 10⁻⁴ T, theo hướng vuông góc với đường sức từ. Tính số vòng quay của proton trong một giây.",
        "image": None,
        "options": [
            "1,526",
            "1526",
            "486",
            "4800"
        ],
        "answerIndex": 1,
        "idea": "Số vòng quay trong 1 giây chính là tần số f = 1/T = qB / (2πm).",
        "formula": "f = q·B / (2π·m)",
        "formulaVars": "q = 1,6·10⁻¹⁹ C; B = 10⁻⁴ T; m = 1,67·10⁻²⁷ kg",
        "quickTip": "f = 1,6e-19 · 1e-4 / (2π · 1,67e-27) ≈ 1525 Hz ≈ 1526 vòng/s → B.",
        "trapNotes": [
            "Sai bậc 1000",
            "Đúng: 1525–1526 vòng/s",
            "Sai số",
            "Sai số"
        ],
        "solution": "Tần số quay f = qB/(2πm) = (1,6·10⁻¹⁹ · 10⁻⁴) / (2 · 3,14 · 1,67·10⁻²⁷) ≈ 1526 vòng/s.",
        "pdfWarning": None
    },
    {
        "id": "ch04_042",
        "chapter": CH_NAME,
        "topic": "Chồng chất từ trường (2 dây song song)",
        "difficulty": "easy",
        "isRepresentative": False,
        "patternGroup": "ch04_hai_day_song_song",
        "question": "Hai dây dẫn song song cách nhau một khoảng d = 8 cm, dòng điện chạy trong hai dây là I = 10 A. Dòng điện chạy trong dây dẫn cùng chiều nhau. Cảm ứng từ tại những điểm nằm cách đều hai dây dẫn (tại trung điểm nối hai dây) là bao nhiêu?",
        "image": None,
        "options": [
            "0",
            "10⁻⁴ T",
            "2·10⁻⁴ T",
            "3·10⁻⁴ T"
        ],
        "answerIndex": 0,
        "idea": "Hai dòng điện bằng nhau (I = 10 A) và cùng chiều: tại trung điểm nối hai dây, B⃗₁ và B⃗₂ cùng độ lớn, ngược chiều nên triệt tiêu nhau.",
        "formula": "B = |B₁ − B₂| = 0",
        "formulaVars": "I₁ = I₂ = 10 A; r₁ = r₂ = d/2 = 4 cm",
        "quickTip": "Cùng chiều, cùng I tại trung điểm → B = 0 ngay lập tức (chọn A).",
        "trapNotes": [
            "Đúng: B₁ = B₂ và ngược chiều nên B = 0",
            "Đây là đáp án khi 2 dòng NGƯỢC chiều (Câu 43)",
            "Sai số",
            "Sai số"
        ],
        "solution": "Tại trung điểm giữa hai dây song song có dòng điện cùng chiều và cùng cường độ I = 10 A, hai vectơ cảm ứng từ B⃗₁ và B⃗₂ bằng nhau về độ lớn và ngược chiều nên B = 0 T.",
        "pdfWarning": None
    },
    {
        "id": "ch04_043",
        "chapter": CH_NAME,
        "topic": "Chồng chất từ trường (2 dây song song)",
        "difficulty": "easy",
        "isRepresentative": False,
        "patternGroup": "ch04_hai_day_song_song",
        "question": "Hai dây dẫn song song cách nhau một khoảng d = 8 cm, dòng điện chạy trong hai dây là I = 10 A. Dòng điện chạy trong dây dẫn ngược chiều nhau. Cảm ứng từ tại những điểm nằm cách đều hai dây dẫn (tại trung điểm nối hai dây) là bao nhiêu?",
        "image": None,
        "options": [
            "10⁻⁴ T",
            "2·10⁻⁴ T",
            "3·10⁻⁴ T",
            "4·10⁻⁴ T"
        ],
        "answerIndex": 0,
        "idea": "Hai dòng ngược chiều tại trung điểm (r = d/2 = 4 cm = 0,04 m): B⃗₁ và B⃗₂ cùng chiều nên B = B₁ + B₂ = 2B₁.",
        "formula": "B = 2 · (2·10⁻⁷ · I / r)",
        "formulaVars": "I = 10 A; r = d/2 = 0,04 m",
        "quickTip": "Ngược chiều tại trung điểm → CỘNG đôi: B = 2 · (2·10⁻⁷ · 10 / 0,04) = 10⁻⁴ T → A.",
        "trapNotes": [
            "Đúng: 0,5·10⁻⁴ + 0,5·10⁻⁴ = 10⁻⁴ T",
            "Quên chia đôi d (lấy nhầm r = 8 cm? Không, lấy nhầm gấp đôi)",
            "Sai số",
            "Sai số"
        ],
        "solution": "Khoảng cách từ trung điểm tới mỗi dây là r = 4 cm = 0,04 m. B₁ = B₂ = 2·10⁻⁷·10/0,04 = 0,5·10⁻⁴ T. Do 2 dòng ngược chiều nên B⃗₁ ↑↑ B⃗₂ ⇒ B = 2·0,5·10⁻⁴ = 10⁻⁴ T.",
        "pdfWarning": None
    },
    {
        "id": "ch04_044",
        "chapter": CH_NAME,
        "topic": "Chồng chất từ trường (2 dây song song)",
        "difficulty": "medium",
        "isRepresentative": False,
        "patternGroup": "ch04_hai_day_song_song",
        "question": "Hai dây dẫn thẳng dài đặt song song cách nhau một khoảng d = 50 cm, dòng điện chạy trong hai dây là I₁ = 3 A, I₂ = 2 A. Dòng điện chạy trong dây dẫn cùng chiều nhau. Cảm ứng từ tại những điểm M nằm cách dòng điện I₁ là 30 cm và dòng điện I₂ là 40 cm là bao nhiêu?",
        "image": None,
        "options": [
            "1,24·10⁻⁴ T",
            "2,24·10⁻⁴ T",
            "3,24·10⁻⁴ T",
            "4,24·10⁻⁴ T"
        ],
        "answerIndex": 1,
        "idea": "30² + 40² = 50² ⇒ tam giác vuông tại M ⇒ B⃗₁ ⊥ B⃗₂ ⇒ B = √(B₁² + B₂²).",
        "formula": "B₁ = 2·10⁻⁷·I₁/r₁ | B₂ = 2·10⁻⁷·I₂/r₂ | B = √(B₁² + B₂²)",
        "formulaVars": "r₁ = 0,3 m; r₂ = 0,4 m; I₁ = 3 A; I₂ = 2 A",
        "quickTip": "30-40-50 tam giác vuông! B₁ = 2·10⁻⁶ T, B₂ = 10⁻⁶ T ⇒ B = √5·10⁻⁶ ≈ 2,24·10⁻⁶ T (PDF gõ nhầm mũ 10⁻⁴ T ở cả 4 đáp án → chọn B).",
        "trapNotes": [
            "Sai phần số (1,24)",
            "Đúng theo PDF (2,24), lưu ý giá trị vật lý đúng là 2,24·10⁻⁶ T",
            "Sai phần số (3,24)",
            "Sai phần số (4,24)"
        ],
        "solution": "Do 30² + 40² = 50² nên B⃗₁ ⊥ B⃗₂. B₁ = 2·10⁻⁷·3/0,3 = 2·10⁻⁶ T; B₂ = 2·10⁻⁷·2/0,4 = 1·10⁻⁶ T. Suy ra B = √(2² + 1²)·10⁻⁶ = √5·10⁻⁶ ≈ 2,24·10⁻⁶ T. (Đề PDF in nhầm 10⁻⁴ T ở cả 4 phương án).",
        "pdfWarning": "[CẦN KIỂM TRA] PDF in nhầm bậc 10⁻⁴ T ở cả 4 đáp án (tính đúng theo số liệu là 2,24·10⁻⁶ T)."
    }
]

def main():
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    js_body = json.dumps(QUESTIONS, ensure_ascii=False, indent=2)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write("window.QUIZ_DATA = window.QUIZ_DATA || [];\n")
        f.write(f"window.QUIZ_DATA.push(...{js_body});\n")
    print(f"Wrote {len(QUESTIONS)} questions to {OUT_PATH}")

    with open(INDEX_HTML, "r", encoding="utf-8") as f:
        html = f.read()

    tag = '  <script src="data/ch04.js"></script>'
    if 'src="data/ch04.js"' not in html:
        target = '  <script src="data/ch03.js"></script>'
        if target in html:
            html = html.replace(target, f"{target}\n{tag}", 1)
        else:
            html = html.replace('  <script src="data/flashcards.js"></script>', f'{tag}\n  <script src="data/flashcards.js"></script>', 1)
        with open(INDEX_HTML, "w", encoding="utf-8") as f:
            f.write(html)
        print("Inserted ch04.js script tag into index.html")
    else:
        print("ch04.js script tag already in index.html")


if __name__ == "__main__":
    main()
