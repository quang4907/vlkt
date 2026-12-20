window.QUIZ_DATA = window.QUIZ_DATA || [];
window.QUIZ_DATA.push(...[
  {
    "id": "ch03_001",
    "chapter": "Chương 3: Tĩnh điện học",
    "topic": "Định luật bảo toàn điện tích & Coulomb",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch03_coulomb",
    "question": "Hai vật tích điện +16 C và −5 C trao đổi điện tích với nhau. Điện tích lúc sau của hai vật đó không thể có giá trị nào sau đây?",
    "image": null,
    "options": [
      "+5 C, +6 C",
      "+4 C, +4 C",
      "−3 C, +14 C",
      "−9 C, +20 C"
    ],
    "answerIndex": 1,
    "idea": "Áp dụng định luật bảo toàn điện tích: tổng điện tích trước (+16 + (−5) = +11 C) phải bằng tổng điện tích sau.",
    "formula": "q₁ + q₂ = q₁' + q₂'",
    "formulaVars": "Tổng ban đầu = 16 − 5 = +11 C",
    "quickTip": "Cộng nhẩm 4 cặp: A(11), B(8 ≠ 11), C(11), D(11) → chọn B ngay!",
    "trapNotes": [
      "5 + 6 = 11 (hợp lệ)",
      "Đúng cần chọn: 4 + 4 = 8 ≠ 11",
      "-3 + 14 = 11 (hợp lệ)",
      "-9 + 20 = 11 (hợp lệ)"
    ],
    "solution": "Tổng điện tích hệ cô lập là +16 − 5 = +11 C; chỉ cặp B (+4 + 4 = +8 C) vi phạm bảo toàn điện tích.",
    "pdfWarning": null
  },
  {
    "id": "ch03_002",
    "chapter": "Chương 3: Tĩnh điện học",
    "topic": "Cường độ điện trường của điện tích điểm",
    "difficulty": "easy",
    "isRepresentative": true,
    "patternGroup": "ch03_e_diem",
    "question": "Điện tích Q = −5·10⁻⁸ C đặt trong không khí. Độ lớn của vector cường độ điện trường do điện tích Q gây ra tại điểm M cách nó 30 cm có giá trị nào sau đây?",
    "image": null,
    "options": [
      "15 kV/m",
      "5 kV/m",
      "15 V/m",
      "5 V/m"
    ],
    "answerIndex": 1,
    "idea": "Đổi r = 30 cm = 0,3 m rồi thay vào E = k·|Q| / (ε·r²) (không khí ε = 1).",
    "formula": "E = k · |Q| / (ε · r²)",
    "formulaVars": "k = 9·10⁹ N·m²/C², |Q| = 5·10⁻⁸ C, r = 0,3 m, ε = 1",
    "quickTip": "9·10⁹ · 5·10⁻⁸ / 0,09 = 450 / 0,09 = 5000 V/m = 5 kV/m → B.",
    "trapNotes": [
      "Sai số",
      "Đúng: 5000 V/m = 5 kV/m",
      "Sai đơn vị",
      "Sai đơn vị (V/m vs kV/m)"
    ],
    "solution": "E = 9·10⁹ · 5·10⁻⁸ / (0,3)² = 5000 V/m = 5 kV/m.",
    "pdfWarning": null
  },
  {
    "id": "ch03_003",
    "chapter": "Chương 3: Tĩnh điện học",
    "topic": "Nguyên lý chồng chất điện trường",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch03_chong_chat_e",
    "question": "Hai quả cầu nhỏ giống hệt nhau, tích điện cùng dấu, đặt tại A và B. Mỗi quả cầu gây ra tại trung điểm M của AB một điện trường có cường độ là E₁ = 300 V/m và E₂ = 200 V/m. Nếu cho 2 quả cầu tiếp xúc nhau rồi đưa về vị trí cũ thì cường độ điện trường tại M là:",
    "image": null,
    "options": [
      "500 V/m",
      "250 V/m",
      "100 V/m",
      "0 V/m"
    ],
    "answerIndex": 3,
    "idea": "Hai quả cầu giống hệt nhau tiếp xúc nhau ⇒ điện tích chia đều q₁' = q₂' = (q₁ + q₂)/2. Tại trung điểm M, hai vector điện trường cùng độ lớn, ngược chiều nên triệt tiêu nhau.",
    "formula": "q₁' = q₂' = (q₁ + q₂)/2 ⇒ E⃗₁' + E⃗₂' = 0",
    "formulaVars": "—",
    "quickTip": "Hai điện tích BẰNG NHAU cùng dấu thì điện trường tại TRUNG ĐIỂM luôn bằng 0 → D!",
    "trapNotes": [
      "Sai",
      "Sai",
      "Sai",
      "Đúng: 0 V/m"
    ],
    "solution": "Sau tiếp xúc, hai quả cầu có cùng điện tích nên gây ra tại trung điểm M hai vector E⃗₁', E⃗₂' cùng độ lớn và ngược chiều ⇒ E_M = 0.",
    "pdfWarning": null
  },
  {
    "id": "ch03_004",
    "chapter": "Chương 3: Tĩnh điện học",
    "topic": "Lý thuyết điện trường tĩnh",
    "difficulty": "easy",
    "isRepresentative": true,
    "patternGroup": "ch03_ly_thuyet_e",
    "question": "Phát biểu nào sau đây là SAI?",
    "image": null,
    "options": [
      "Vector cường độ điện trường là đại lượng đặc trưng cho điện trường về phương diện tác dụng lực.",
      "Trong môi trường điện môi đẳng hướng, cường độ điện trường giảm ε lần so với trong chân không.",
      "Đơn vị đo cường độ điện trường là vôn trên mét (V/m).",
      "Điện trường tĩnh là điện trường có cường độ E không đổi tại mọi điểm."
    ],
    "answerIndex": 3,
    "idea": "Phân biệt 'điện trường tĩnh' (do điện tích đứng yên sinh ra, không đổi theo thời gian) với 'điện trường đều' (E giống nhau tại mọi điểm).",
    "formula": "Điện trường tĩnh: E⃗ không đổi theo thời gian; Điện trường đều: E⃗ như nhau mọi điểm",
    "formulaVars": "—",
    "quickTip": "Không đổi tại mọi điểm là điện trường ĐỀU, không phải điện trường tĩnh → D sai!",
    "trapNotes": [
      "Đúng",
      "Đúng",
      "Đúng",
      "Sai cần chọn: nhầm định nghĩa điện trường tĩnh với điện trường đều"
    ],
    "solution": "Điện trường có E⃗ như nhau tại mọi điểm là điện trường đều; điện trường tĩnh chỉ là điện trường không đổi theo thời gian (E vẫn có thể thay đổi theo vị trí).",
    "pdfWarning": null
  },
  {
    "id": "ch03_005",
    "chapter": "Chương 3: Tĩnh điện học",
    "topic": "Nguyên lý chồng chất điện trường",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch03_chong_chat_e",
    "question": "Hai điện tích điểm Q₁, Q₂ lần lượt gây ra tại M các vector cường độ điện trường E⃗₁ và E⃗₂. Phát biểu nào sau đây là đúng, khi nói về vector cường độ điện trường tổng hợp tại M?",
    "image": null,
    "options": [
      "E⃗ = E⃗₁ + E⃗₂ nếu Q₁, Q₂ cùng dấu.",
      "E⃗ = E⃗₁ − E⃗₂ nếu Q₁, Q₂ trái dấu.",
      "Luôn tính bởi công thức: E⃗ = E⃗₁ + E⃗₂",
      "E = E₁ + E₂"
    ],
    "answerIndex": 2,
    "idea": "Theo nguyên lý chồng chất điện trường, phép cộng VECTOR E⃗ = E⃗₁ + E⃗₂ luôn đúng trong mọi trường hợp (bất kể dấu của Q₁, Q₂).",
    "formula": "E⃗ = E⃗₁ + E⃗₂",
    "formulaVars": "—",
    "quickTip": "Cộng VECTOR luôn là dấu + (còn độ lớn mới xét cùng/ngược chiều) → C.",
    "trapNotes": [
      "Thiếu (đúng cả khi trái dấu)",
      "Sai (vector luôn cộng)",
      "Đúng",
      "Sai (đây là độ lớn, chỉ đúng khi cùng hướng)"
    ],
    "solution": "Nguyên lý chồng chất điện trường luôn là tổng vector E⃗ = E⃗₁ + E⃗₂.",
    "pdfWarning": null
  },
  {
    "id": "ch03_006",
    "chapter": "Chương 3: Tĩnh điện học",
    "topic": "Định lý Ostrogradsky-Gauss & Vật dẫn",
    "difficulty": "easy",
    "isRepresentative": true,
    "patternGroup": "ch03_gauss",
    "question": "Mặt phẳng (P) rộng vô hạn, tích điện đều với mật độ điện mặt σ. Cường độ điện trường do mặt phẳng này gây ra tại điểm M trong không khí, cách (P) một khoảng a được tính bởi biểu thức nào sau đây?",
    "image": null,
    "options": [
      "E = σ / ε₀",
      "E = 2σ / ε₀",
      "E = σ / (2ε₀)",
      "E = σ / (2aε₀)"
    ],
    "answerIndex": 2,
    "idea": "Mặt phẳng vô hạn tích điện đều tạo ra điện trường ĐỀU (không phụ thuộc khoảng cách a): E = |σ| / (2εε₀).",
    "formula": "E = |σ| / (2·ε·ε₀)",
    "formulaVars": "σ: mật độ điện mặt (C/m²), ε₀ = 8,854·10⁻¹² C²/(N·m²)",
    "quickTip": "Mặt phẳng vô hạn → điện trường đều (không có a) và có số 2 ở mẫu → C.",
    "trapNotes": [
      "Đây là điện trường giữa 2 bản tụ phẳng",
      "Sai",
      "Đúng: σ/(2ε₀)",
      "Sai (phụ thuộc a)"
    ],
    "solution": "Theo định lý Gauss, mặt phẳng vô hạn tích điện đều gây ra E = σ/(2ε₀) (không phụ thuộc khoảng cách a).",
    "pdfWarning": null
  },
  {
    "id": "ch03_007",
    "chapter": "Chương 3: Tĩnh điện học",
    "topic": "Định lý Ostrogradsky-Gauss & Vật dẫn",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch03_ly_thuyet_vat_dan",
    "question": "Một vật dẫn tích điện thì điện tích của vật dẫn đó sẽ phân bố:",
    "image": null,
    "options": [
      "đều trong toàn thể tích vật dẫn.",
      "đều trên bề mặt vật dẫn.",
      "chỉ bên trong lòng vật dẫn.",
      "chỉ trên bề mặt vật dẫn, phụ thuộc hình dáng bề mặt."
    ],
    "answerIndex": 3,
    "idea": "Vật dẫn cân bằng tĩnh điện: điện tích chỉ nằm ở mặt ngoài và tập trung nhiều ở chỗ mũi nhọn (bán kính cong nhỏ).",
    "formula": "Vật dẫn cân bằng tĩnh điện: ρ_trong = 0, E_trong = 0",
    "formulaVars": "—",
    "quickTip": "Điện tích ở vật dẫn chỉ nằm trên bề mặt và phụ thuộc hình dáng (mũi nhọn tích nhiều hơn) → D.",
    "trapNotes": [
      "Sai",
      "Chỉ đều nếu là mặt cầu",
      "Sai",
      "Đúng"
    ],
    "solution": "Trên vật dẫn cân bằng tĩnh điện, điện tích chỉ phân bố trên bề mặt ngoài và mật độ phụ thuộc vào độ cong bề mặt.",
    "pdfWarning": null
  },
  {
    "id": "ch03_008",
    "chapter": "Chương 3: Tĩnh điện học",
    "topic": "Định lý Ostrogradsky-Gauss & Vật dẫn",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch03_ly_thuyet_vat_dan",
    "question": "Một quả cầu đặc mang điện, phát biểu nào sau đây là sai?",
    "image": null,
    "options": [
      "Điện tích chỉ tập trung trên bề mặt ngoài quả cầu",
      "Điện tích phân bố đều trên bề mặt ngoài quả cầu",
      "Cường độ điện trường ở bên trong quả cầu khác không",
      "Điện thế bên trong quả cầu khác không"
    ],
    "answerIndex": 2,
    "idea": "Với quả cầu vật dẫn (kim loại) mang điện cân bằng tĩnh điện, bên trong quả cầu cường độ điện trường bằng 0 (E_trong = 0) và điện thế không đổi (V = kQ/R ≠ 0).",
    "formula": "Bên trong vật dẫn: E = 0, V = const ≠ 0",
    "formulaVars": "—",
    "quickTip": "Bên trong quả cầu kim loại: E = 0 (nên câu C nói E ≠ 0 là SAI) → C.",
    "trapNotes": [
      "Đúng",
      "Đúng (vì đối xứng cầu)",
      "Sai cần chọn: bên trong vật dẫn E = 0",
      "Đúng: V = kQ/R ≠ 0"
    ],
    "solution": "Bên trong quả cầu dẫn mang điện, cường độ điện trường luôn bằng 0, còn điện thế thì hằng số khác 0.",
    "pdfWarning": null
  },
  {
    "id": "ch03_009",
    "chapter": "Chương 3: Tĩnh điện học",
    "topic": "Chuyển động của điện tích trong điện trường",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch03_ly_thuyet_e",
    "question": "Một điện tích điểm dương q, khối lượng m, lúc đầu đứng yên. Sau đó được thả nhẹ vào điện trường đều có vector cường độ điện trường E⃗ hướng dọc theo chiều dương của trục Ox (bỏ qua trọng lực và sức cản). Chuyển động của q có tính chất nào sau đây?",
    "image": null,
    "options": [
      "Thẳng nhanh dần đều theo chiều dương của trục Ox với gia tốc a = qE/m",
      "Thẳng nhanh dần đều theo chiều âm của trục Ox với gia tốc a = qE/m",
      "Thẳng đều theo chiều dương của trục Ox",
      "Thẳng đều theo chiều âm của trục Ox"
    ],
    "answerIndex": 0,
    "idea": "Vì q > 0 nên lực điện F⃗ = qE⃗ cùng chiều E⃗ (+Ox). Lực không đổi tác dụng lên vật đứng yên ⇒ thẳng nhanh dần đều theo +Ox với a = F/m = qE/m.",
    "formula": "F⃗ = q·E⃗; a = q·E / m",
    "formulaVars": "q > 0 ⇒ F⃗ cùng chiều E⃗",
    "quickTip": "q > 0 → đi theo chiều E⃗ (+Ox), có lực là có gia tốc → A.",
    "trapNotes": [
      "Đúng",
      "Sai chiều (chỉ đúng nếu q < 0)",
      "Sai (có lực nên có gia tốc)",
      "Sai"
    ],
    "solution": "Do q > 0 nên F⃗ = qE⃗ hướng theo +Ox, gây gia tốc không đổi a = qE/m giúp vật chuyển động thẳng nhanh dần đều theo +Ox.",
    "pdfWarning": null
  },
  {
    "id": "ch03_010",
    "chapter": "Chương 3: Tĩnh điện học",
    "topic": "Điện trường của vòng dây & dây dài vô hạn",
    "difficulty": "medium",
    "isRepresentative": true,
    "patternGroup": "ch03_vong_day",
    "question": "Một vòng dây tròn, bán kính R tích điện đều với điện tích tổng cộng là Q, đặt trong không khí. Cường độ điện trường tại điểm M trên trục vòng dây, cách tâm vòng dây một đoạn R được tính theo biểu thức nào sau đây? (k = 9·10⁹ Nm²/C²)",
    "image": null,
    "options": [
      "E = k·|Q| / R²",
      "E = k·|Q| / (√2·R²)",
      "E = k·|Q| / (2√2·R²)",
      "E = 0"
    ],
    "answerIndex": 2,
    "idea": "Áp dụng công thức điện trường trên trục vòng dây cách tâm đoạn h: E = k·|Q|·h / (R² + h²)^(3/2), rồi thay h = R.",
    "formula": "E = k·|Q|·h / (R² + h²)^(3/2)",
    "formulaVars": "h = R ⇒ (R² + R²)^(3/2) = 2√2·R³",
    "quickTip": "Thay h = R: k|Q|R / (2√2·R³) = k|Q| / (2√2·R²) → C.",
    "trapNotes": [
      "Sai (đây là điện tích điểm)",
      "Thiếu hệ số 2 ở mẫu",
      "Đúng: k|Q|/(2√2·R²)",
      "Sai (chỉ = 0 tại tâm h = 0)"
    ],
    "solution": "Thay h = R vào E = k|Q|h / (R² + h²)^(3/2) ta được E = k|Q|R / (2√2·R³) = k|Q| / (2√2·R²).",
    "pdfWarning": null
  },
  {
    "id": "ch03_011",
    "chapter": "Chương 3: Tĩnh điện học",
    "topic": "Điện trường của vòng dây & dây dài vô hạn",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch03_vong_day",
    "question": "Một vòng dây tròn, bán kính R tích điện đều với điện tích tổng cộng là Q, đặt trong không khí. Cường độ điện trường tại tâm vòng dây được tính theo biểu thức nào sau đây? (k = 9·10⁹ Nm²/C²)",
    "image": null,
    "options": [
      "E = k·|Q| / R²",
      "E = k·|Q| / (√2·R²)",
      "E = k·|Q| / (2√2·R²)",
      "E = 0"
    ],
    "answerIndex": 3,
    "idea": "Tại tâm vòng dây (h = 0), các phần tử đối xứng nhau trên vòng dây gây ra các vector điện trường triệt tiêu từng đôi một.",
    "formula": "h = 0 ⇒ E_tâm = 0",
    "formulaVars": "—",
    "quickTip": "Tại tâm hình đối xứng tích điện đều luôn có E = 0 → D.",
    "trapNotes": [
      "Sai",
      "Sai",
      "Sai",
      "Đúng: E = 0"
    ],
    "solution": "Do tính đối xứng của vòng dây tích điện đều, cường độ điện trường tại tâm bằng 0.",
    "pdfWarning": null
  },
  {
    "id": "ch03_012",
    "chapter": "Chương 3: Tĩnh điện học",
    "topic": "Nguyên lý chồng chất điện trường",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch03_chong_chat_e",
    "question": "Trong chân không tại 6 đỉnh của lục giác đều cạnh a, người ta đặt 6 điện tích điểm cùng độ lớn q, gồm 3 điện tích âm và 3 điện tích dương đặt xen kẽ (k = 9·10⁹ Nm²/C²). Cường độ điện trường tại tâm O của lục giác đó bằng:",
    "image": null,
    "options": [
      "E = kq/a²",
      "E = 6kq/a²",
      "E = 3kq/a²",
      "E = 0"
    ],
    "answerIndex": 3,
    "idea": "3 điện tích dương ở 3 đỉnh tam giác đều (hợp lực = 0 tại tâm O), 3 điện tích âm ở 3 đỉnh tam giác đều còn lại (hợp lực cũng = 0 tại tâm O) ⇒ E_O = 0.",
    "formula": "E⃗_O = E⃗₊ + E⃗₋ = 0 + 0 = 0",
    "formulaVars": "—",
    "quickTip": "3 dương đối xứng đều + 3 âm đối xứng đều ⇒ tổng = 0 → D.",
    "trapNotes": [
      "Sai",
      "Sai",
      "Sai",
      "Đúng: E = 0"
    ],
    "solution": "3 điện tích dương tạo thành tam giác đều nên triệt tiêu nhau tại tâm O; tương tự 3 điện tích âm cũng triệt tiêu nhau ⇒ E_O = 0.",
    "pdfWarning": null
  },
  {
    "id": "ch03_013",
    "chapter": "Chương 3: Tĩnh điện học",
    "topic": "Điện trường của vòng dây & dây dài vô hạn",
    "difficulty": "easy",
    "isRepresentative": true,
    "patternGroup": "ch03_day_dai",
    "question": "Một sợi dây thẳng dài vô hạn, đặt trong không khí, tích điện đều với mật độ điện tích dài λ. Cường độ điện trường do sợi dây này gây ra tại điểm M cách dây một đoạn h được tính bởi biểu thức nào sau đây? (k = 9·10⁹ Nm²/C²)",
    "image": null,
    "options": [
      "E = k·|λ| / h",
      "E = 2k·|λ| / h",
      "E = k·|λ| / h²",
      "E = k·|λ| / (2h)"
    ],
    "answerIndex": 1,
    "idea": "Nhớ công thức dây thẳng dài vô hạn tích điện đều: E = |λ| / (2πε₀h) = 2k|λ| / h (vì k = 1/(4πε₀)).",
    "formula": "E = 2·k·|λ| / h",
    "formulaVars": "λ: mật độ điện dài (C/m), h: khoảng cách đến dây (m), k = 9·10⁹",
    "quickTip": "Dây dài vô hạn: bậc 1 ở mẫu (h, không phải h²) và có số 2 trên tử (2k|λ|/h) → B.",
    "trapNotes": [
      "Thiếu hệ số 2",
      "Đúng: 2k|λ|/h",
      "Sai bậc h²",
      "Sai hệ số"
    ],
    "solution": "Từ định lý Gauss cho mặt trụ: E = |λ|/(2πε₀h) = 2k|λ|/h.",
    "pdfWarning": null
  },
  {
    "id": "ch03_014",
    "chapter": "Chương 3: Tĩnh điện học",
    "topic": "Điện trường của vòng dây & dây dài vô hạn",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch03_day_dai",
    "question": "Một sợi dây thẳng dài vô hạn, đặt trong không khí, tích điện đều với mật độ điện tích dài λ = −6·10⁻⁹ C/m. Cường độ điện trường do sợi dây này gây ra tại điểm M cách dây một đoạn h = 20 cm là:",
    "image": null,
    "options": [
      "270 V/m",
      "1350 V/m",
      "540 V/m",
      "135 V/m"
    ],
    "answerIndex": 2,
    "idea": "Đổi h = 20 cm = 0,2 m, thay vào E = 2k|λ|/h.",
    "formula": "E = 2·k·|λ| / h",
    "formulaVars": "k = 9·10⁹, |λ| = 6·10⁻⁹ C/m, h = 0,2 m",
    "quickTip": "2 · 9·10⁹ · 6·10⁻⁹ / 0,2 = 108 / 0,2 = 540 V/m → C.",
    "trapNotes": [
      "Bẫy quên nhân 2",
      "Sai số",
      "Đúng: 540 V/m",
      "Sai số"
    ],
    "solution": "E = 2·9·10⁹·6·10⁻⁹ / 0,2 = 540 V/m.",
    "pdfWarning": null
  },
  {
    "id": "ch03_015",
    "chapter": "Chương 3: Tĩnh điện học",
    "topic": "Định lý Ostrogradsky-Gauss & Vật dẫn",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch03_gauss",
    "question": "Mặt phẳng (P) rộng vô hạn, tích điện đều với mật độ điện mặt σ = 17,7·10⁻¹⁰ C/m². Cường độ điện trường do mặt phẳng này gây ra tại điểm M trong không khí, cách (P) một khoảng a = 10 cm có giá trị nào sau đây?",
    "image": null,
    "options": [
      "100 V/m",
      "10 V/m",
      "1000 V/m",
      "200 V/m"
    ],
    "answerIndex": 0,
    "idea": "Dùng E = σ / (2ε₀) với ε₀ = 8,85·10⁻¹² (khoảng cách a = 10 cm là dữ kiện gây nhiễu!).",
    "formula": "E = σ / (2·ε₀)",
    "formulaVars": "σ = 17,7·10⁻¹⁰ C/m², ε₀ = 8,854·10⁻¹²",
    "quickTip": "Để ý 17,7 = 2 × 8,85! Nên 17,7·10⁻¹⁰ / (2·8,85·10⁻¹²) = 100 V/m → A.",
    "trapNotes": [
      "Đúng: 100 V/m",
      "Sai bậc 10",
      "Sai bậc 10",
      "Sai"
    ],
    "solution": "E = 17,7·10⁻¹⁰ / (2 · 8,854·10⁻¹²) ≈ 100 V/m.",
    "pdfWarning": null
  },
  {
    "id": "ch03_016",
    "chapter": "Chương 3: Tĩnh điện học",
    "topic": "Định luật bảo toàn điện tích & Coulomb",
    "difficulty": "easy",
    "isRepresentative": true,
    "patternGroup": "ch03_can_bang_dien_tich",
    "question": "Đặt 2 điện tích điểm q và 4q tại A và B cách nhau 30 cm. Hỏi phải đặt một điện tích thử tại điểm M trên đoạn AB, cách A bao nhiêu để nó đứng yên?",
    "image": null,
    "options": [
      "7,5 cm",
      "10 cm",
      "20 cm",
      "22,5 cm"
    ],
    "answerIndex": 1,
    "idea": "Hai điện tích cùng dấu nên điểm cân bằng M nằm TRONG đoạn AB và gần điện tích nhỏ hơn (gần A): r_A / r_B = √(|q₁|/|q₂|) = 1/2.",
    "formula": "r_A / r_B = √(|q₁|/|q₂|); r_A + r_B = AB",
    "formulaVars": "AB = 30 cm, q₁ = q, q₂ = 4q",
    "quickTip": "Tỉ lệ độ lớn 1 : 4 ⇒ tỉ lệ khoảng cách 1 : 2 ⇒ 30 cm chia 3 phần, cách A 1 phần = 10 cm → B.",
    "trapNotes": [
      "Sai",
      "Đúng: 10 cm",
      "Đây là khoảng cách tới B",
      "Sai"
    ],
    "solution": "r_B = 2r_A và r_A + r_B = 30 ⇒ 3r_A = 30 ⇒ r_A = 10 cm.",
    "pdfWarning": null
  },
  {
    "id": "ch03_017",
    "chapter": "Chương 3: Tĩnh điện học",
    "topic": "Định luật bảo toàn điện tích & Coulomb",
    "difficulty": "easy",
    "isRepresentative": true,
    "patternGroup": "ch03_coulomb",
    "question": "Hai điện tích điểm q₁ = 3 μC và q₂ = 12 μC đặt các nhau một khoảng 30 cm trong không khí thì tương tác nhau một lực bao nhiêu Newton?",
    "image": null,
    "options": [
      "0,36 N",
      "3,6 N",
      "0,036 N",
      "36 N"
    ],
    "answerIndex": 1,
    "idea": "Đổi μC → 10⁻⁶ C và cm → m, rồi thay vào định luật Coulomb F = k|q₁q₂|/r².",
    "formula": "F = k · |q₁·q₂| / (ε · r²)",
    "formulaVars": "k = 9·10⁹, q₁ = 3·10⁻⁶ C, q₂ = 12·10⁻⁶ C, r = 0,3 m",
    "quickTip": "9·10⁹ · 3·10⁻⁶ · 12·10⁻⁶ / 0,09 = 3,6 N → B.",
    "trapNotes": [
      "Sai bậc 10",
      "Đúng: 3,6 N",
      "Sai bậc 10",
      "Sai bậc 10"
    ],
    "solution": "F = 9·10⁹ · 3·10⁻⁶ · 12·10⁻⁶ / 0,3² = 3,6 N.",
    "pdfWarning": null
  },
  {
    "id": "ch03_018",
    "chapter": "Chương 3: Tĩnh điện học",
    "topic": "Định luật bảo toàn điện tích & Coulomb",
    "difficulty": "medium",
    "isRepresentative": false,
    "patternGroup": "ch03_coulomb",
    "question": "Hai quả cầu kim loại nhỏ, giống hệt nhau, tích điện q₁ = 2 μC; q₂ = −4 μC, đặt cách nhau một khoảng r trong không khí thì hút nhau một lực F₁ = 16 N. Nếu cho chúng chạm nhau rồi đưa về vị trí cũ thì chúng:",
    "image": null,
    "options": [
      "không tương tác với nhau nữa.",
      "hút nhau một lực F₂ = 2 N.",
      "đẩy nhau một lực F₂ = 2 N.",
      "tương tác với nhau một lực F₂ ≠ 2 N."
    ],
    "answerIndex": 2,
    "idea": "Chạm nhau rồi tách ra ⇒ q₁' = q₂' = (q₁ + q₂)/2 = −1 μC (cùng dấu nên ĐẨY nhau!). Lập tỉ số F₂/F₁ = |q₁'q₂'| / |q₁q₂|.",
    "formula": "q' = (q₁ + q₂)/2; F₂/F₁ = (q'²) / |q₁·q₂|",
    "formulaVars": "q₁ = 2 μC, q₂ = −4 μC, q' = −1 μC",
    "quickTip": "Cùng dấu ⇒ ĐẨY nhau (loại B); |q'²|/|q₁q₂| = 1/8 ⇒ F₂ = 16/8 = 2 N → C.",
    "trapNotes": [
      "Sai",
      "Bẫy 'hút nhau' (cùng dấu phải đẩy)",
      "Đúng: đẩy nhau 2 N",
      "Sai"
    ],
    "solution": "Sau tiếp xúc q₁' = q₂' = −1 μC (cùng dấu nên đẩy). F₂ = 16 · (1·1)/(2·4) = 2 N.",
    "pdfWarning": null
  },
  {
    "id": "ch03_019",
    "chapter": "Chương 3: Tĩnh điện học",
    "topic": "Định luật bảo toàn điện tích & Coulomb",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch03_coulomb",
    "question": "Trong chân không 2 điện tích điểm cách nhau 10 cm thì hút nhau một lực 10⁻⁶ N. Nếu đem chúng đến vị trí mới cách nhau 2 cm thì lực tương tác giữa chúng sẽ là:",
    "image": null,
    "options": [
      "2,5·10⁻⁵ N",
      "5·10⁻⁶ N",
      "8·10⁻⁶ N",
      "4·10⁻⁸ N"
    ],
    "answerIndex": 0,
    "idea": "Lực Coulomb tỉ lệ nghịch với bình phương khoảng cách: F₂/F₁ = (r₁/r₂)².",
    "formula": "F₂ = F₁ · (r₁ / r₂)²",
    "formulaVars": "r₁ = 10 cm, r₂ = 2 cm, F₁ = 10⁻⁶ N",
    "quickTip": "Khoảng cách giảm 5 lần (10 → 2) ⇒ lực tăng 5² = 25 lần = 25·10⁻⁶ = 2,5·10⁻⁵ N → A.",
    "trapNotes": [
      "Đúng: 2,5·10⁻⁵ N",
      "Sai",
      "Sai",
      "Sai"
    ],
    "solution": "F₂ = 10⁻⁶ · (10/2)² = 25·10⁻⁶ = 2,5·10⁻⁵ N.",
    "pdfWarning": null
  },
  {
    "id": "ch03_020",
    "chapter": "Chương 3: Tĩnh điện học",
    "topic": "Định luật bảo toàn điện tích & Coulomb",
    "difficulty": "medium",
    "isRepresentative": false,
    "patternGroup": "ch03_can_bang_dien_tich",
    "question": "Có 2 điện tích điểm q₁, q₂ bằng nhau nhưng trái dấu, đặt trên đường thẳng xy như hình vẽ (q₁ < 0 bên trái, q₂ > 0 bên phải). Đặt thêm điện tích điểm Q < 0 trên đường thẳng xy thì lực tác dụng lên Q:",
    "image": "assets/ch03_cau20.png",
    "options": [
      "có chiều về phía x, nếu Q đặt trên đoạn x − q₁.",
      "có chiều về phía y, nếu Q đặt trên đoạn q₂ − y.",
      "có chiều về phía q₁, nếu Q đặt trên đoạn q₁ − q₂.",
      "có giá trị bằng không, nếu Q đặt tại trung điểm của đoạn q₁ − q₂."
    ],
    "answerIndex": 0,
    "idea": "Q < 0 đặt trên đoạn x − q₁ (gần q₁ < 0 hơn): lực đẩy của q₁ hướng về x lớn hơn lực hút của q₂ hướng về y (do r₁ < r₂ và |q₁| = |q₂|) ⇒ hợp lực hướng về phía x.",
    "formula": "F₁ = k|q₁Q|/r₁² > F₂ = k|q₂Q|/r₂² (vì r₁ < r₂)",
    "formulaVars": "Q < 0, q₁ < 0, q₂ > 0, |q₁| = |q₂|",
    "quickTip": "Q < 0 gần q₁ < 0 bị đẩy mạnh về phía x → A.",
    "trapNotes": [
      "Đúng",
      "Sai (gần q₂ > 0 bị hút về q₁, tức phía x)",
      "Sai (bị q₁ đẩy và q₂ hút đều về phía y)",
      "Sai (2 lực cùng chiều về y nên khác 0)"
    ],
    "solution": "Khi Q < 0 đặt trên đoạn x − q₁, nó gần q₁ (< 0) hơn nên lực đẩy của q₁ về phía x thắng lực hút của q₂ về phía y.",
    "pdfWarning": null
  },
  {
    "id": "ch03_021",
    "chapter": "Chương 3: Tĩnh điện học",
    "topic": "Định lý Ostrogradsky-Gauss & Vật dẫn",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch03_gauss",
    "question": "Trong hệ SI, đơn vị đo thông lượng điện cảm Φ_D là:",
    "image": null,
    "options": [
      "vôn trên mét (V/m)",
      "vôn mét (Vm)",
      "coulomb trên mét vuông (C/m²)",
      "coulomb (C)"
    ],
    "answerIndex": 3,
    "idea": "Theo định lý Gauss cho vector điện cảm D⃗: Φ_D = ∮D⃗·dS⃗ = ∑q_i ⇒ đơn vị của Φ_D chính là đơn vị của điện tích (Coulomb, C).",
    "formula": "Φ_D = ∑q_i (C)",
    "formulaVars": "Φ_D: thông lượng điện cảm (C); Φ_E: thông lượng điện trường (V·m)",
    "quickTip": "Phân biệt: Thông lượng điện trường Φ_E là V·m, còn thông lượng điện CẢM Φ_D là Coulomb (C) → D!",
    "trapNotes": [
      "Đơn vị của E",
      "Đơn vị của Φ_E",
      "Đơn vị của D (mật độ điện cảm)",
      "Đúng: đơn vị của Φ_D là C"
    ],
    "solution": "Vì Φ_D = ∑q_i nên đơn vị đo thông lượng điện cảm là Coulomb (C).",
    "pdfWarning": null
  },
  {
    "id": "ch03_022",
    "chapter": "Chương 3: Tĩnh điện học",
    "topic": "Định lý Ostrogradsky-Gauss & Vật dẫn",
    "difficulty": "easy",
    "isRepresentative": true,
    "patternGroup": "ch03_gauss",
    "question": "Hai điện tích Q₁ = 8 μC và Q₂ = −5 μC đặt trong không khí và nằm ngoài mặt kín (S). Thông lượng điện trường Φ_E do hai điện tích trên gởi qua mặt (S) có giá trị nào sau đây?",
    "image": null,
    "options": [
      "3·10⁻⁶ (Vm)",
      "3,4·10⁵ (Vm)",
      "0 (Vm)",
      "9·10⁵ (Vm)"
    ],
    "answerIndex": 2,
    "idea": "Định lý Ostrogradsky-Gauss: chỉ tính tổng điện tích NẰM TRONG mặt kín (S). Cả hai nằm NGOÀI ⇒ ∑q_trong = 0 ⇒ Φ_E = 0.",
    "formula": "Φ_E = ∑q_trong / ε₀",
    "formulaVars": "∑q_trong = 0",
    "quickTip": "Thấy chữ 'nằm ngoài mặt kín (S)' ⇒ Φ_E = 0 ngay trong 1 giây → C!",
    "trapNotes": [
      "Sai",
      "Bẫy nếu tính nhầm như nằm trong",
      "Đúng: 0 Vm",
      "Sai"
    ],
    "solution": "Vì cả Q₁ và Q₂ đều nằm ngoài mặt kín (S) nên tổng điện tích bên trong (S) bằng 0 ⇒ Φ_E = 0.",
    "pdfWarning": null
  },
  {
    "id": "ch03_023",
    "chapter": "Chương 3: Tĩnh điện học",
    "topic": "Định lý Ostrogradsky-Gauss & Vật dẫn",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch03_gauss",
    "question": "Hai điện tích Q₁ = 8 μC và Q₂ = −5 μC đặt trong không khí và nằm trong mặt kín (S). Thông lượng điện trường Φ_E do hai điện tích trên gởi qua mặt (S) có giá trị nào sau đây?",
    "image": null,
    "options": [
      "3·10⁻⁶ (Vm)",
      "3,4·10⁵ (Vm)",
      "0 (Vm)",
      "9·10⁵ (Vm)"
    ],
    "answerIndex": 1,
    "idea": "Cả hai nằm TRONG mặt kín (S) ⇒ Φ_E = (Q₁ + Q₂) / ε₀.",
    "formula": "Φ_E = (Q₁ + Q₂) / ε₀",
    "formulaVars": "Q₁ + Q₂ = 8 − 5 = 3 μC = 3·10⁻⁶ C, ε₀ = 8,854·10⁻¹²",
    "quickTip": "3e-6 / 8.854e-12 = 3,39·10⁵ ≈ 3,4·10⁵ Vm → B.",
    "trapNotes": [
      "Đây là tổng điện tích ∑Q",
      "Đúng: 3,4·10⁵ Vm",
      "Sai (nằm ngoài mới = 0)",
      "Sai"
    ],
    "solution": "Φ_E = (8 − 5)·10⁻⁶ / (8,854·10⁻¹²) ≈ 3,4·10⁵ Vm.",
    "pdfWarning": null
  },
  {
    "id": "ch03_024",
    "chapter": "Chương 3: Tĩnh điện học",
    "topic": "Lý thuyết điện trường tĩnh",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch03_ly_thuyet_e",
    "question": "Đường sức của điện trường là đường",
    "image": null,
    "options": [
      "vuông góc với vector cường độ điện trường E⃗ tại điểm đó.",
      "mà tiếp tuyến với nó tại mỗi điểm trùng với phương của vector cường độ điện trường E⃗ tại điểm đó.",
      "mà pháp tuyến với nó tại mỗi điểm trùng với phương của vector cường độ điện trường E⃗ tại điểm đó.",
      "do các hạt nam châm sắt từ vẽ nên."
    ],
    "answerIndex": 1,
    "idea": "Định nghĩa đường sức điện trường: tiếp tuyến tại mỗi điểm trùng với giá của vector E⃗.",
    "formula": "Tiếp tuyến đường sức ∥ E⃗",
    "formulaVars": "—",
    "quickTip": "Đường sức luôn đi với từ khóa 'tiếp tuyến' → B.",
    "trapNotes": [
      "Sai",
      "Đúng",
      "Sai (pháp tuyến là mặt đẳng thế)",
      "Sai (đó là từ phổ)"
    ],
    "solution": "Đường sức điện trường là đường mà tiếp tuyến tại mỗi điểm trùng với phương của vector E⃗ tại điểm đó.",
    "pdfWarning": null
  },
  {
    "id": "ch03_025",
    "chapter": "Chương 3: Tĩnh điện học",
    "topic": "Định lý Ostrogradsky-Gauss & Vật dẫn",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch03_gauss",
    "question": "Nếu điện thông gởi qua mặt kín (S) mà bằng 0 thì",
    "image": null,
    "options": [
      "bên trong (S) không có điện tích.",
      "tổng điện tích bên trong (S) bằng 0.",
      "đường sức điện trường đi vào (S) nhưng không đi ra khỏi nó.",
      "bên trong (S) không có điện trường."
    ],
    "answerIndex": 1,
    "idea": "Theo định lý Gauss: Φ_E = ∑q_trong / ε₀ = 0 ⇔ ∑q_trong = 0 (có thể có nhiều điện tích trái dấu triệt tiêu tổng, chứ không nhất thiết không có điện tích).",
    "formula": "Φ_E = 0 ⇔ ∑q_trong = 0",
    "formulaVars": "—",
    "quickTip": "Tổng đại số bằng 0 (vd +q và −q), không phải không có điện tích → B.",
    "trapNotes": [
      "Quá hẹp (có thể có +q và −q)",
      "Đúng",
      "Sai",
      "Sai"
    ],
    "solution": "Φ_E = ∑q_trong / ε₀ = 0 suy ra tổng đại số các điện tích bên trong (S) bằng 0.",
    "pdfWarning": null
  },
  {
    "id": "ch03_026",
    "chapter": "Chương 3: Tĩnh điện học",
    "topic": "Định lý Ostrogradsky-Gauss & Vật dẫn",
    "difficulty": "medium",
    "isRepresentative": false,
    "patternGroup": "ch03_ly_thuyet_vat_dan",
    "question": "Tích điện Q < 0 cho một quả tạ hình cầu bằng thép. Phát biểu nào sau đây là SAI?",
    "image": null,
    "options": [
      "Điện tích không phân bố trong lòng quả tạ.",
      "Ở trong lòng quả tạ, cường độ điện trường triệt tiêu.",
      "Điện tích phân bố đều trên bề mặt quả tạ.",
      "Điện thế tại tâm O lớn hơn ở bề mặt quả tạ."
    ],
    "answerIndex": 3,
    "idea": "Vật dẫn cân bằng tĩnh điện là một khối ĐẲNG THẾ: mọi điểm bên trong và trên bề mặt đều có CÙNG điện thế V_O = V_bề mặt.",
    "formula": "Vật dẫn cân bằng: E_trong = 0 ⇒ V = const mọi điểm",
    "formulaVars": "—",
    "quickTip": "Vật dẫn là khối đẳng thế ⇒ V_tâm = V_bề mặt, không thể lớn hơn → D sai!",
    "trapNotes": [
      "Đúng",
      "Đúng",
      "Đúng (vì hình cầu đối xứng)",
      "Sai cần chọn: V_O = V_bề mặt"
    ],
    "solution": "Vì cường độ điện trường bên trong vật dẫn bằng 0 nên toàn bộ quả tạ là khối đẳng thế: V_tâm = V_bề mặt.",
    "pdfWarning": null
  },
  {
    "id": "ch03_027",
    "chapter": "Chương 3: Tĩnh điện học",
    "topic": "Định luật bảo toàn điện tích & Coulomb",
    "difficulty": "medium",
    "isRepresentative": false,
    "patternGroup": "ch03_coulomb",
    "question": "Cho ba điện tích điểm q₁ = q₂ = q₃ = q = 6 μC đặt tại ba đỉnh của tam giác đều ABC, cạnh a = 10 cm (trong chân không). Tính lực tác dụng lên điện tích q₁ (k = 9·10⁹ Nm²/C²).",
    "image": null,
    "options": [
      "F = 2kq²/a² = 64,8 N",
      "F = kq²√3/a² = 56,1 N",
      "F = kq²√3/(2a²) = 28,1 N",
      "F = kq²/a² = 32,4 N"
    ],
    "answerIndex": 1,
    "idea": "q₂ và q₃ tác dụng lên q₁ hai lực cùng độ lớn F₀ = kq²/a² hợp với nhau góc 60° ⇒ hợp lực F = 2·F₀·cos30° = F₀√3.",
    "formula": "F = 2 · (kq²/a²) · cos(30°) = kq²√3 / a²",
    "formulaVars": "q = 6·10⁻⁶ C, a = 0,1 m",
    "quickTip": "Hai lực bằng nhau hợp góc 60° ⇒ hợp lực nhân √3 → B.",
    "trapNotes": [
      "Sai (nhân 2)",
      "Đúng: 56,1 N",
      "Sai (chia 2)",
      "Đây chỉ là 1 lực thành phần"
    ],
    "solution": "F = 2·(kq²/a²)·cos30° = √3·9·10⁹·(6·10⁻⁶)² / 0,1² ≈ 56,1 N.",
    "pdfWarning": null
  },
  {
    "id": "ch03_028",
    "chapter": "Chương 3: Tĩnh điện học",
    "topic": "Nguyên lý chồng chất điện trường",
    "difficulty": "medium",
    "isRepresentative": true,
    "patternGroup": "ch03_chong_chat_e",
    "question": "Hai điện tích điểm Q₁ = 8 μC, Q₂ = −6 μC đặt tại hai điểm A, B cách nhau 10 cm trong không khí. Tính độ lớn của vector cường độ điện trường do hai điện tích này gây ra tại điểm M, biết MA = 8 cm, MB = 6 cm.",
    "image": null,
    "options": [
      "18,75·10⁶ V/m",
      "7,2·10⁶ V/m",
      "5,85·10⁶ V/m",
      "6,48·10⁶ V/m"
    ],
    "answerIndex": 0,
    "idea": "Nhận xét 6² + 8² = 10² ⇒ tam giác AMB vuông tại M ⇒ E⃗₁ ⊥ E⃗₂ ⇒ E_M = √(E₁² + E₂²).",
    "formula": "E_M = √(E₁² + E₂²); E_i = k|Q_i|/r_i²",
    "formulaVars": "MA = 0,08 m, MB = 0,06 m",
    "quickTip": "Bộ ba Pytago (6-8-10) → vuông góc! Tính E₁ = 11,25·10⁶, E₂ = 15·10⁶ ⇒ √(11,25² + 15²) = 18,75·10⁶ → A.",
    "trapNotes": [
      "Đúng: 18,75·10⁶ V/m",
      "Sai",
      "Sai",
      "Sai"
    ],
    "solution": "Tam giác AMB vuông tại M nên E_M = √(E₁² + E₂²) = √((11,25·10⁶)² + (15·10⁶)²) = 18,75·10⁶ V/m.",
    "pdfWarning": null
  },
  {
    "id": "ch03_029",
    "chapter": "Chương 3: Tĩnh điện học",
    "topic": "Nguyên lý chồng chất điện trường",
    "difficulty": "medium",
    "isRepresentative": false,
    "patternGroup": "ch03_chong_chat_e",
    "question": "Hai điện tích điểm Q₁ = 8 μC, Q₂ = −6 μC đặt tại hai điểm A, B cách nhau 10 cm trong không khí. Tính độ lớn của vector cường độ điện trường do hai điện tích này gây ra tại điểm M, biết MA = 10 cm, MB = 20 cm.",
    "image": null,
    "options": [
      "3,6·10⁶ V/m",
      "7,2·10⁶ V/m",
      "5,85·10⁶ V/m",
      "8,55·10⁶ V/m"
    ],
    "answerIndex": 2,
    "idea": "MB − MA = 20 − 10 = 10 cm = AB ⇒ M nằm NGOÀI đoạn AB về phía A. Vì Q₁, Q₂ trái dấu nên E⃗₁ và E⃗₂ ngược chiều ⇒ E_M = |E₁ − E₂|.",
    "formula": "E_M = |E₁ − E₂|",
    "formulaVars": "MA = 0,1 m, MB = 0,2 m",
    "quickTip": "E₁ = 9e9*8e-6/0.01 = 7,2·10⁶; E₂ = 9e9*6e-6/0.04 = 1,35·10⁶ ⇒ 7,2 − 1,35 = 5,85·10⁶ → C.",
    "trapNotes": [
      "Sai",
      "Đây chỉ là E₁",
      "Đúng: 5,85·10⁶ V/m",
      "Bẫy dấu cộng (7,2 + 1,35)"
    ],
    "solution": "M nằm ngoài đoạn AB về phía A, hai vector ngược chiều nên E_M = |7,2·10⁶ − 1,35·10⁶| = 5,85·10⁶ V/m.",
    "pdfWarning": null
  },
  {
    "id": "ch03_030",
    "chapter": "Chương 3: Tĩnh điện học",
    "topic": "Nguyên lý chồng chất điện trường",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch03_chong_chat_e",
    "question": "Hai điện tích điểm Q₁ = 8 μC, Q₂ = −6 μC đặt tại hai điểm A, B cách nhau 10 cm trong không khí. Tính độ lớn của vector cường độ điện trường do hai điện tích này gây ra tại điểm M, biết MA = 5 cm, MB = 5 cm.",
    "image": null,
    "options": [
      "50,4·10⁶ V/m",
      "7,2·10⁶ V/m",
      "5,85·10⁶ V/m",
      "0 V/m"
    ],
    "answerIndex": 0,
    "idea": "MA + MB = 10 cm = AB ⇒ M là trung điểm đoạn AB. Vì Q₁ > 0, Q₂ < 0 nên cả E⃗₁ và E⃗₂ đều hướng về B (cùng chiều) ⇒ E_M = E₁ + E₂.",
    "formula": "E_M = E₁ + E₂",
    "formulaVars": "MA = MB = 0,05 m",
    "quickTip": "9e9*(8e-6 + 6e-6)/0.05² = 50,4·10⁶ V/m → A.",
    "trapNotes": [
      "Đúng: 50,4·10⁶ V/m",
      "Sai",
      "Sai",
      "Sai"
    ],
    "solution": "Tại trung điểm M, E⃗₁ và E⃗₂ cùng hướng về B nên E_M = 9·10⁹·(8 + 6)·10⁻⁶ / 0,05² = 50,4·10⁶ V/m.",
    "pdfWarning": null
  },
  {
    "id": "ch03_031",
    "chapter": "Chương 3: Tĩnh điện học",
    "topic": "Định lý Ostrogradsky-Gauss & Vật dẫn",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch03_gauss",
    "question": "Một mặt cầu (S) bao kín một điện tích q. Nếu giá trị của q tăng lên 3 lần thì điện thông gửi qua (S):",
    "image": null,
    "options": [
      "tăng 3 lần",
      "không thay đổi",
      "giảm 3 lần",
      "tăng 9 lần"
    ],
    "answerIndex": 0,
    "idea": "Φ_E = q / ε₀ tỉ lệ bậc nhất với q.",
    "formula": "Φ_E = q / ε₀",
    "formulaVars": "—",
    "quickTip": "q tăng 3 lần ⇒ Φ_E tăng 3 lần → A.",
    "trapNotes": [
      "Đúng",
      "Sai",
      "Sai",
      "Sai"
    ],
    "solution": "Vì Φ_E = q/ε₀ nên khi q tăng 3 lần thì điện thông tăng 3 lần.",
    "pdfWarning": null
  },
  {
    "id": "ch03_032",
    "chapter": "Chương 3: Tĩnh điện học",
    "topic": "Công của lực điện & Điện thế",
    "difficulty": "easy",
    "isRepresentative": true,
    "patternGroup": "ch03_cong_dien_the",
    "question": "Gọi W_M, W_N là thế năng của điện tích q trong điện trường tại M, N; V_M, V_N là điện thế tại M, N và A_MN là công của lực điện trường làm di chuyển điện tích q từ M đến N. Quan hệ nào sau đây là đúng?",
    "image": null,
    "options": [
      "A_MN = q(V_M − V_N) = W_M − W_N",
      "A_MN = (W_M − W_N)/q = V_M − V_N",
      "A_MN = |q|(V_M − V_N) = W_M − W_N",
      "A_MN = q(V_N − V_M) = W_N − W_M"
    ],
    "answerIndex": 0,
    "idea": "Công bằng độ giảm thế năng: A_MN = W_M − W_N = q(V_M − V_N) (q giữ nguyên dấu đại số!).",
    "formula": "A_MN = q·(V_M − V_N) = W_M − W_N",
    "formulaVars": "q: điện tích đại số (C), V: điện thế (V)",
    "quickTip": "Đi từ M đến N là (M − N) và q KHÔNG có trị tuyệt đối → A.",
    "trapNotes": [
      "Đúng",
      "Thiếu q (bên phải là U_MN)",
      "Sai (không có |q|)",
      "Ngược dấu (N − M)"
    ],
    "solution": "Công lực điện từ M đến N bằng độ giảm thế năng: A_MN = W_M − W_N = q(V_M − V_N).",
    "pdfWarning": null
  },
  {
    "id": "ch03_033",
    "chapter": "Chương 3: Tĩnh điện học",
    "topic": "Định lý Ostrogradsky-Gauss & Vật dẫn",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch03_gauss",
    "question": "Tại A và B cách nhau 20 cm ta đặt 2 điện tích điểm q_A = −5·10⁻⁹ C, q_B = 5·10⁻⁹ C. Tính điện thông Φ_E do hệ điện tích này gởi qua mặt cầu tâm B, bán kính R = 10 cm.",
    "image": null,
    "options": [
      "5·10⁻⁹ (Vm)",
      "565 (Vm)",
      "4,4·10⁻²⁰ (Vm)",
      "0 (Vm)"
    ],
    "answerIndex": 1,
    "idea": "Mặt cầu tâm B bán kính R = 10 cm chỉ chứa q_B bên trong (vì AB = 20 cm > 10 cm nên q_A nằm ngoài!).",
    "formula": "Φ_E = q_B / ε₀",
    "formulaVars": "q_B = 5·10⁻⁹ C, ε₀ = 8,854·10⁻¹²",
    "quickTip": "5e-9 / 8.854e-12 = 564,7 ≈ 565 Vm → B.",
    "trapNotes": [
      "Đây là giá trị q_B",
      "Đúng: 565 Vm",
      "Sai",
      "Sai (chỉ = 0 nếu mặt cầu chứa cả q_A và q_B)"
    ],
    "solution": "Chỉ có q_B nằm trong mặt cầu bán kính 10 cm: Φ_E = 5·10⁻⁹ / 8,854·10⁻¹² ≈ 565 Vm.",
    "pdfWarning": null
  },
  {
    "id": "ch03_034",
    "chapter": "Chương 3: Tĩnh điện học",
    "topic": "Định lý Ostrogradsky-Gauss & Vật dẫn",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch03_ly_thuyet_vat_dan",
    "question": "Quả cầu kim loại rỗng, bán kính 10 cm, tích điện Q = 6 μC, đặt trong không khí. Tính cường độ điện trường tại tâm O của quả cầu.",
    "image": null,
    "options": [
      "E = 5,4·10⁶ V/m",
      "E = 5,4·10⁸ V/m",
      "E = 5,4·10⁹ V/m",
      "E = 0 V/m"
    ],
    "answerIndex": 3,
    "idea": "Bên trong quả cầu kim loại rỗng cân bằng tĩnh điện, cường độ điện trường tại mọi điểm (kể cả tâm O) đều bằng 0.",
    "formula": "r < R ⇒ E = 0",
    "formulaVars": "—",
    "quickTip": "Trong lòng vật dẫn kim loại: E = 0 ngay lập tức → D!",
    "trapNotes": [
      "Đây là E ở bề mặt r = R",
      "Sai",
      "Sai",
      "Đúng: E = 0"
    ],
    "solution": "Tại mọi điểm bên trong quả cầu kim loại rỗng mang điện, cường độ điện trường E = 0.",
    "pdfWarning": null
  },
  {
    "id": "ch03_035",
    "chapter": "Chương 3: Tĩnh điện học",
    "topic": "Cường độ điện trường của điện tích điểm",
    "difficulty": "medium",
    "isRepresentative": false,
    "patternGroup": "ch03_e_diem",
    "question": "Hai điểm A, B cùng nằm trên một đường sức điện trường của một điện tích điểm. Biết rằng cường độ điện trường tại A là E_A = 400 V/m; tại B là E_B = 100 V/m. Cường độ điện trường tại trung điểm của AB là:",
    "image": null,
    "options": [
      "150 V/m",
      "250 V/m",
      "177,8 V/m",
      "189,8 V/m"
    ],
    "answerIndex": 2,
    "idea": "E ~ 1/r². Vì E_A = 4·E_B ⇒ r_B = 2·r_A. Trung điểm M có r_M = (r_A + r_B)/2 = 1,5·r_A ⇒ E_M = E_A / 1,5².",
    "formula": "1/√E_M = ½·(1/√E_A + 1/√E_B)",
    "formulaVars": "E_A = 400 V/m, E_B = 100 V/m",
    "quickTip": "400 / 1,5² = 400 / 2,25 = 177,8 V/m → C (đừng cộng chia đôi ra 250!).",
    "trapNotes": [
      "Sai",
      "Bẫy trung bình cộng (400+100)/2",
      "Đúng: 177,8 V/m",
      "Sai"
    ],
    "solution": "r_B = 2r_A ⇒ r_M = 1,5r_A ⇒ E_M = 400 / 1,5² ≈ 177,8 V/m.",
    "pdfWarning": null
  },
  {
    "id": "ch03_036",
    "chapter": "Chương 3: Tĩnh điện học",
    "topic": "Công của lực điện & Điện thế",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch03_cong_dien_the",
    "question": "Một electron bay từ điểm A đến điểm B trong điện trường có điện thế V_A = 150 (V); V_B = 50 (V). Công của lực điện trường để di chuyển (e) có giá trị bằng bao nhiêu?",
    "image": null,
    "options": [
      "8,1·10⁻¹⁷ J",
      "−8,1·10⁻¹⁷ J",
      "1,6·10⁻¹⁷ J",
      "−1,6·10⁻¹⁷ J"
    ],
    "answerIndex": 3,
    "idea": "Dùng A_AB = q·(V_A − V_B), chú ý electron mang điện tích âm q = −1,6·10⁻¹⁹ C!",
    "formula": "A_AB = q · (V_A − V_B)",
    "formulaVars": "q = −1,6·10⁻¹⁹ C, V_A = 150 V, V_B = 50 V",
    "quickTip": "−1,6·10⁻¹⁹ · (150 − 50) = −1,6·10⁻¹⁷ J → D (chú ý dấu âm của electron!).",
    "trapNotes": [
      "Sai",
      "Sai",
      "Bẫy quên dấu âm của electron",
      "Đúng: −1,6·10⁻¹⁷ J"
    ],
    "solution": "A_AB = (−1,6·10⁻¹⁹)·(150 − 50) = −1,6·10⁻¹⁷ J.",
    "pdfWarning": null
  },
  {
    "id": "ch03_037",
    "chapter": "Chương 3: Tĩnh điện học",
    "topic": "Định luật bảo toàn điện tích & Coulomb",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch03_coulomb",
    "question": "Hai điện tích điểm đặt trong chân không cách nhau 4 cm đẩy nhau một lực F = 10 N. Để lực đẩy giữa chúng là 2,5 N thì khoảng cách giữa chúng là:",
    "image": null,
    "options": [
      "1 cm",
      "4 cm",
      "8 cm",
      "10 cm"
    ],
    "answerIndex": 2,
    "idea": "Lực giảm 4 lần (10 → 2,5) ⇒ khoảng cách phải tăng √4 = 2 lần.",
    "formula": "r₂ / r₁ = √(F₁ / F₂)",
    "formulaVars": "r₁ = 4 cm, F₁ = 10 N, F₂ = 2,5 N",
    "quickTip": "4 × 2 = 8 cm → C.",
    "trapNotes": [
      "Sai",
      "Sai",
      "Đúng: 8 cm",
      "Sai"
    ],
    "solution": "r₂ = 4 · √(10 / 2,5) = 4 · 2 = 8 cm.",
    "pdfWarning": null
  },
  {
    "id": "ch03_038",
    "chapter": "Chương 3: Tĩnh điện học",
    "topic": "Tụ điện phẳng",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch03_ly_thuyet_e",
    "question": "Điện trường giữa hai bản tụ của một tụ điện phẳng là E. Nếu kéo cho khoảng cách giữa hai bản tụ tăng lên gấp đôi thì cường độ điện trường trong bản tụ sau khi kéo so với trước:",
    "image": null,
    "options": [
      "Tăng 2 lần",
      "Giảm 2 lần",
      "Tăng 4 lần",
      "Không thay đổi"
    ],
    "answerIndex": 3,
    "idea": "Tụ điện phẳng tích điện (không nối nguồn, Q = const): cường độ điện trường giữa hai bản là E = σ/ε₀ = Q/(ε₀S), KHÔNG phụ thuộc khoảng cách d giữa hai bản.",
    "formula": "E = σ / ε₀ = Q / (ε₀·S)",
    "formulaVars": "—",
    "quickTip": "Tụ cô lập (Q = const) thì E = σ/ε₀ không phụ thuộc d → Không thay đổi (D).",
    "trapNotes": [
      "Sai",
      "Chỉ đúng nếu tụ vẫn nối với nguồn U = const",
      "Sai",
      "Đúng"
    ],
    "solution": "Cường độ điện trường giữa hai bản tụ phẳng cô lập là E = σ/ε₀, không phụ thuộc khoảng cách giữa hai bản nên không đổi.",
    "pdfWarning": null
  },
  {
    "id": "ch03_039",
    "chapter": "Chương 3: Tĩnh điện học",
    "topic": "Công của lực điện & Điện thế",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch03_cong_dien_the",
    "question": "Điện tích q di chuyển trong điện trường của điện tích Q, từ điểm M đến điểm N, cách Q những khoảng r_M, r_N trong không khí. Biểu thức nào sau đây tính công của lực điện trường? (k = 9·10⁹ Nm²/C²)",
    "image": null,
    "options": [
      "A = q·(kQ/r_M − kQ/r_N)",
      "A = |q|·(kQ/r_M − kQ/r_N)",
      "A = q·(kQ/r_N − kQ/r_M)",
      "A = k·|Qq|·(1/r_M − 1/r_N)"
    ],
    "answerIndex": 0,
    "idea": "Thay điện thế của điện tích điểm V = kQ/r vào A_MN = q(V_M − V_N).",
    "formula": "A_MN = q·(V_M − V_N) = q·(kQ/r_M − kQ/r_N)",
    "formulaVars": "—",
    "quickTip": "Không có trị tuyệt đối |q| và đi từ M → N nên (1/r_M − 1/r_N) → A.",
    "trapNotes": [
      "Đúng",
      "Sai (có trị tuyệt đối)",
      "Ngược dấu (N − M)",
      "Sai (có trị tuyệt đối)"
    ],
    "solution": "Vì V_M = kQ/r_M và V_N = kQ/r_N nên A_MN = q(kQ/r_M − kQ/r_N).",
    "pdfWarning": null
  },
  {
    "id": "ch03_040",
    "chapter": "Chương 3: Tĩnh điện học",
    "topic": "Định luật bảo toàn điện tích & Coulomb",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch03_coulomb",
    "question": "Phát biểu nào sau đây là SAI?",
    "image": null,
    "options": [
      "Hai điện tích cùng dấu thì đẩy nhau, trái dấu thì hút nhau.",
      "Điện tích của một hệ cô lập luôn không đổi.",
      "Điện tích của electron là điện tích nguyên tố.",
      "Lực tương tác giữa các điện tích điểm tỉ lệ nghịch với khoảng cách giữa chúng."
    ],
    "answerIndex": 3,
    "idea": "Định luật Coulomb: lực tỉ lệ nghịch với BÌNH PHƯƠNG khoảng cách (1/r²), không phải tỉ lệ nghịch với r.",
    "formula": "F ~ 1 / r²",
    "formulaVars": "—",
    "quickTip": "Thiếu chữ 'bình phương' là sai ngay → D.",
    "trapNotes": [
      "Đúng",
      "Đúng",
      "Đúng",
      "Sai cần chọn: tỉ lệ nghịch với bình phương khoảng cách"
    ],
    "solution": "Lực tương tác Coulomb tỉ lệ nghịch với bình phương khoảng cách giữa hai điện tích điểm.",
    "pdfWarning": null
  },
  {
    "id": "ch03_041",
    "chapter": "Chương 3: Tĩnh điện học",
    "topic": "Định luật bảo toàn điện tích & Coulomb",
    "difficulty": "medium",
    "isRepresentative": false,
    "patternGroup": "ch03_can_bang_dien_tich",
    "question": "Hai điện tích điểm cùng dấu q₁ và q₂ (q₁ = 4q₂) đặt tại A và B cách nhau một khoảng 3a trong không khí. Đặt điện tích điểm Q trên đoạn AB, cách B một khoảng a. Lực tổng hợp do q₁ và q₂ tác dụng lên Q có đặc điểm gì?",
    "image": null,
    "options": [
      "Luôn hướng về A.",
      "Luôn hướng về B.",
      "Luôn bằng không",
      "Hướng về A nếu Q trái dấu với q₁."
    ],
    "answerIndex": 2,
    "idea": "Q cách B đoạn a ⇒ cách A đoạn 2a. Kiểm tra tỉ số F₁/F₂ = (q₁/(2a)²) / (q₂/a²) = 4/4 = 1 ⇒ hai lực luôn bằng nhau và ngược chiều!",
    "formula": "F₁ = k|4q₂·Q|/(2a)² = k|q₂·Q|/a² = F₂",
    "formulaVars": "r_A = 2a, r_B = a, q₁ = 4q₂",
    "quickTip": "Q nằm đúng điểm cân bằng (cách A 2a, cách B a) nên hợp lực luôn = 0 bất kể dấu của Q → C!",
    "trapNotes": [
      "Sai",
      "Sai",
      "Đúng: luôn bằng 0",
      "Sai"
    ],
    "solution": "Vì r_A = 2a và r_B = a nên F₁ = F₂ và ngược chiều với mọi Q ⇒ hợp lực luôn bằng 0.",
    "pdfWarning": null
  }
]);
