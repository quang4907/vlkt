window.QUIZ_DATA = window.QUIZ_DATA || [];
window.QUIZ_DATA.push(...[
  {
    "id": "ch01_001",
    "chapter": "Chương 1: Cơ học",
    "topic": "Chuyển động thẳng đều & biến đổi đều",
    "difficulty": "easy",
    "isRepresentative": true,
    "patternGroup": "ch01_ly_thuyet_cd",
    "question": "Có thể phát biểu như thế nào sau đây về tính chất của chuyển động thẳng đều?",
    "image": null,
    "options": [
      "Tọa độ chất điểm là một hàm số bậc nhất theo thời gian",
      "Quãng đường đi đường giảm dần theo thời gian",
      "Vận tốc tăng dần theo thời gian",
      "Gia tốc luôn dương"
    ],
    "answerIndex": 0,
    "idea": "Viết phương trình chuyển động thẳng đều x = x₀ + v·t (v = const ≠ 0): x có dạng bậc nhất theo t.",
    "formula": "x = x₀ + v·t (v = const)",
    "formulaVars": "x₀: tọa độ đầu (m), v: vận tốc không đổi (m/s), t: thời gian (s)",
    "quickTip": "Thẳng đều thì a = 0, v = const ⇒ loại C, D; quãng đường s = |v|t luôn tăng ⇒ loại B → A.",
    "trapNotes": [
      "Đúng: x = x₀ + vt là hàm bậc nhất theo t",
      "Sai: quãng đường luôn tăng theo t",
      "Sai: vận tốc không đổi",
      "Sai: gia tốc a = 0"
    ],
    "solution": "Trong chuyển động thẳng đều, v = const nên x = x₀ + vt là hàm bậc nhất theo thời gian.",
    "pdfWarning": null
  },
  {
    "id": "ch01_002",
    "chapter": "Chương 1: Cơ học",
    "topic": "Chuyển động thẳng đều & biến đổi đều",
    "difficulty": "medium",
    "isRepresentative": false,
    "patternGroup": "ch01_ly_thuyet_cd",
    "question": "Một vật đang chuyển động thẳng nhanh dần đều và có gia tốc a > 0. Đổi chiều (+) trên quỹ đạo, gia tốc trở thành a < 0. Chuyển động của vật thay đổi ra sao?",
    "image": null,
    "options": [
      "Trở thành chuyển động chậm dần",
      "Trở thành chuyển động đều",
      "Vẫn nhanh dần đều nhưng vận tốc tăng chậm hơn trước",
      "Không thay đổi"
    ],
    "answerIndex": 3,
    "idea": "Đổi chiều trục tọa độ làm CẢ vận tốc v và gia tốc a đổi dấu (a > 0 thành a < 0, v > 0 thành v < 0), nên tích a·v vẫn dương (> 0) — bản chất chuyển động không đổi.",
    "formula": "Nhanh dần đều ⇔ a·v > 0; Chậm dần đều ⇔ a·v < 0",
    "formulaVars": "a: gia tốc đại số, v: vận tốc đại số",
    "quickTip": "Đổi chiều trục Ox là việc của người quan sát, vật thật bên ngoài không hề thay đổi chuyển động → D!",
    "trapNotes": [
      "PDF TÔ ĐỎ NHẦM A: chỉ thấy a < 0 mà quên v cũng đổi dấu thành v < 0",
      "Sai",
      "Sai",
      "Đúng: đổi hệ trục tọa độ không làm đổi bản chất chuyển động"
    ],
    "solution": "Khi đổi chiều (+) trên quỹ đạo, cả v và a cùng đổi dấu nên tích a·v vẫn > 0, chuyển động của vật không thay đổi.",
    "pdfWarning": "[CẦN KIỂM TRA] PDF gốc tô đỏ A là SAI; đổi chiều trục tọa độ không làm đổi tính chất nhanh dần đều → đáp án đúng là D."
  },
  {
    "id": "ch01_003",
    "chapter": "Chương 1: Cơ học",
    "topic": "Chuyển động thẳng đều & biến đổi đều",
    "difficulty": "medium",
    "isRepresentative": false,
    "patternGroup": "ch01_ly_thuyet_cd",
    "question": "Một vật chuyển động thẳng nhanh dần đều và có gia tốc a > 0. Đổi chiều vector gia tốc để có a⃗' = −a⃗ và cũng đổi chiều (+) trên quỹ đạo. Gia tốc mới có giá trị đại số a' > 0. Chuyển động của vật thay đổi ra sao?",
    "image": null,
    "options": [
      "Ngừng lại (vật dừng lại)",
      "Chuyển động đều",
      "Chuyển động chậm dần",
      "Chuyển động nhanh dần"
    ],
    "answerIndex": 2,
    "idea": "Ban đầu nhanh dần đều (a⃗ cùng chiều v⃗). Đổi chiều vector gia tốc a⃗' = −a⃗ ⇒ a⃗' ngược chiều v⃗ ⇒ chuyển động trở thành chậm dần!",
    "formula": "a⃗' · v⃗ < 0 ⇒ Chậm dần",
    "formulaVars": "a⃗': vector gia tốc mới, v⃗: vector vận tốc",
    "quickTip": "Đổi chiều vector gia tốc (khác với chỉ đổi chiều trục!) làm gia tốc ngược chiều vận tốc → chậm dần (C).",
    "trapNotes": [
      "Sai (chỉ dừng tức thời tại một thời điểm sau đó)",
      "Sai (a' ≠ 0)",
      "Đúng: a⃗' ngược chiều v⃗ nên chậm dần",
      "Sai"
    ],
    "solution": "Ban đầu a⃗ cùng chiều v⃗; khi đảo chiều vector a⃗' = −a⃗ thì a⃗' ngược chiều v⃗ nên vật chuyển động chậm dần.",
    "pdfWarning": null
  },
  {
    "id": "ch01_004",
    "chapter": "Chương 1: Cơ học",
    "topic": "Rơi tự do & Ném ngang/xiên",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch01_roi_tu_do",
    "question": "Thả rơi tự do hai vật có khối lượng khác nhau từ một độ cao xuống đất trong môi trường chân không. Kết luận nào sau đây là đúng?",
    "image": null,
    "options": [
      "Hai vật chạm đất cùng lúc",
      "Vật có khối lượng lớn hơn chạm đất trước vật có khối lượng bé hơn",
      "Vật có khối lượng lớn hơn chạm đất sau vật có khối lượng bé hơn",
      "Không xác định vật nào rơi chạm đất trước"
    ],
    "answerIndex": 0,
    "idea": "Trong chân không mọi vật rơi tự do cùng gia tốc g = const nên thời gian rơi t = √(2h/g) không phụ thuộc khối lượng.",
    "formula": "t = √(2h/g)",
    "formulaVars": "h: độ cao (m), g: gia tốc trọng trường (m/s²)",
    "quickTip": "Chân không → bỏ qua lực cản → nặng nhẹ rơi như nhau → A.",
    "trapNotes": [
      "Đúng",
      "Sai (chỉ xảy ra khi có lực cản không khí)",
      "Sai",
      "Sai"
    ],
    "solution": "Trong chân không, mọi vật rơi tự do với cùng gia tốc g nên chạm đất cùng lúc.",
    "pdfWarning": null
  },
  {
    "id": "ch01_005",
    "chapter": "Chương 1: Cơ học",
    "topic": "Chuyển động tròn đều",
    "difficulty": "easy",
    "isRepresentative": true,
    "patternGroup": "ch01_tron_deu",
    "question": "Bánh xe bán kính R lăn đều không trượt trên đường thẳng n vòng mỗi giây. Tốc độ của bánh xe có biểu thức nào?",
    "image": null,
    "options": [
      "nR",
      "πnR",
      "2πnR",
      "4πnR"
    ],
    "answerIndex": 2,
    "idea": "Lăn không trượt: tốc độ tâm bánh xe bằng tốc độ dài trên vành v = ω·R, với ω = 2π·n (n là số vòng/giây).",
    "formula": "ω = 2π·n; v = ω·R = 2π·n·R",
    "formulaVars": "n: tần số quay (vòng/s), R: bán kính (m), v: tốc độ dài (m/s)",
    "quickTip": "Mỗi vòng đi được chu vi 2πR, n vòng/giây đi được 2πnR → C.",
    "trapNotes": [
      "Thiếu 2π",
      "Thiếu hệ số 2",
      "Đúng: 2πnR",
      "Thừa hệ số 2"
    ],
    "solution": "ω = 2πn ⇒ v = ωR = 2πnR.",
    "pdfWarning": null
  },
  {
    "id": "ch01_006",
    "chapter": "Chương 1: Cơ học",
    "topic": "Động lượng & Va chạm",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch01_dong_luong",
    "question": "Động lượng của vật chuyển động thẳng đều có tính chất nào?",
    "image": null,
    "options": [
      "Không đổi",
      "Biến đổi phương, độ lớn không đổi",
      "Không biến đổi phương, độ lớn biến đổi",
      "Biến đổi phương và độ lớn"
    ],
    "answerIndex": 0,
    "idea": "Thẳng đều có vector vận tốc v⃗ = const (cả hướng và độ lớn) ⇒ p⃗ = m·v⃗ không đổi.",
    "formula": "p⃗ = m · v⃗",
    "formulaVars": "p⃗: động lượng (kg·m/s)",
    "quickTip": "Thẳng đều → v⃗ không đổi → p⃗ không đổi → A.",
    "trapNotes": [
      "Đúng",
      "Đây là tròn đều (câu 13)",
      "Sai",
      "Sai"
    ],
    "solution": "Vì v⃗ = const nên động lượng p⃗ = m·v⃗ không đổi cả phương, chiều và độ lớn.",
    "pdfWarning": null
  },
  {
    "id": "ch01_007",
    "chapter": "Chương 1: Cơ học",
    "topic": "Định luật Newton & Hợp lực",
    "difficulty": "easy",
    "isRepresentative": true,
    "patternGroup": "ch01_newton",
    "question": "Xét các chuyển động sau đây, ở trường hợp nào, vật chuyển động không chịu tác dụng của một hợp lực (hoặc một lực)?",
    "image": null,
    "options": [
      "Thẳng đều",
      "Tròn đều",
      "Thẳng nhanh dần đều",
      "Thẳng chậm dần đều"
    ],
    "answerIndex": 0,
    "idea": "Theo định luật I Newton: hợp lực bằng 0 thì vật đứng yên hoặc chuyển động thẳng đều.",
    "formula": "∑F⃗ = 0 ⇔ a⃗ = 0 ⇔ v⃗ = const",
    "formulaVars": "—",
    "quickTip": "Không có lực (F = 0) ⇒ a = 0 ⇒ thẳng đều → A.",
    "trapNotes": [
      "Đúng",
      "Sai (cần lực hướng tâm)",
      "Sai (cần hợp lực cùng chiều v)",
      "Sai (cần hợp lực ngược chiều v)"
    ],
    "solution": "Theo định luật I Newton, khi hợp lực bằng 0 thì vật chuyển động thẳng đều.",
    "pdfWarning": null
  },
  {
    "id": "ch01_008",
    "chapter": "Chương 1: Cơ học",
    "topic": "Định luật Newton & Hợp lực",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch01_newton",
    "question": "Một vật có khối lượng m treo trong thang máy bằng một dây nhẹ không dãn vào trần thang máy. Trong điều kiện đó vật chịu tác dụng của lực căng dây T⃗ và trọng lực P⃗ = mg⃗. Khi thang máy đi lên nhanh dần đều ta có kết luận nào?",
    "image": null,
    "options": [
      "T = mg",
      "T > mg",
      "T < mg",
      "T = 0"
    ],
    "answerIndex": 1,
    "idea": "Đi lên nhanh dần đều ⇒ vector gia tốc a⃗ hướng LÊN ⇒ lực hướng lên (T) thắng lực hướng xuống (P): T − P = ma ⇒ T = m(g + a) > mg.",
    "formula": "T − mg = m·a ⇒ T = m(g + a) > mg",
    "formulaVars": "T: lực căng dây (N), a > 0 hướng lên",
    "quickTip": "Đi lên nhanh dần hoặc đi xuống chậm dần đều có a⃗ hướng LÊN ⇒ T > mg!",
    "trapNotes": [
      "Đứng yên hoặc đều",
      "Đúng: T > mg",
      "Khi a⃗ hướng xuống",
      "Rơi tự do (a = g xuống)"
    ],
    "solution": "Thang máy đi lên nhanh dần đều nên a⃗ hướng lên, chiếu lên chiều dương hướng lên: T − mg = ma ⇒ T = m(g + a) > mg.",
    "pdfWarning": null
  },
  {
    "id": "ch01_009",
    "chapter": "Chương 1: Cơ học",
    "topic": "Định luật Newton & Hợp lực",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch01_newton",
    "question": "Một vật có khối lượng m treo trong thang máy bằng một dây nhẹ không dãn vào trần thang máy. Trong điều kiện đó vật chịu tác dụng của lực căng dây T⃗ và trọng lực P⃗ = mg⃗. Khi thang máy đi xuống chậm dần đều ta có kết luận nào?",
    "image": null,
    "options": [
      "T = mg",
      "T > mg",
      "T < mg",
      "T = 0"
    ],
    "answerIndex": 1,
    "idea": "Đi xuống (v⃗ hướng xuống) CHẬM dần đều ⇒ gia tốc a⃗ ngược chiều v⃗ tức là a⃗ hướng LÊN ⇒ T − mg = ma > 0 ⇒ T > mg.",
    "formula": "T − mg = m·a ⇒ T > mg",
    "formulaVars": "v⃗ hướng xuống, chậm dần ⇒ a⃗ hướng lên",
    "quickTip": "Chậm dần khi đi xuống ⇒ phanh lại ⇒ dây phải kéo mạnh hơn trọng lực ⇒ T > mg → B.",
    "trapNotes": [
      "Đều",
      "Đúng: T > mg",
      "Nhầm sang đi xuống nhanh dần",
      "Rơi tự do"
    ],
    "solution": "Vì chuyển động đi xuống chậm dần đều nên a⃗ hướng lên, do đó T = m(g + a) > mg.",
    "pdfWarning": null
  },
  {
    "id": "ch01_010",
    "chapter": "Chương 1: Cơ học",
    "topic": "Định luật Newton & Hợp lực",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch01_newton",
    "question": "Vật trượt không vận tốc đầu xuống mặt phẳng nghiêng góc α, tiếp giáp với mặt phẳng ngang. Giả sử chỗ tiếp giáp của hai mặt phẳng, vận tốc chỉ đổi phương mà không ảnh hưởng về độ lớn. Nếu mặt nghiêng có ma sát; mặt phẳng ngang trơn nhẵn thì chuyển động của vật có trạng thái nào?",
    "image": null,
    "options": [
      "Đều trên mặt phẳng nghiêng; chậm dần trên mặt phẳng ngang",
      "Nhanh dần đều trên mặt phẳng nghiêng; đều trên mặt phẳng ngang",
      "Nhanh dần đều trên mặt phẳng nghiêng; chậm dần đều trên mặt phẳng ngang",
      "Đều trên mặt phẳng nghiêng; nhanh dần đều trên mặt phẳng ngang"
    ],
    "answerIndex": 1,
    "idea": "Để trượt được từ v₀ = 0 xuống mặt nghiêng thì hợp lực dọc mặt nghiêng > 0 (gia tốc a = const > 0 ⇒ nhanh dần đều). Sang mặt ngang trơn nhẵn (F_ms = 0), hợp lực = 0 ⇒ chuyển động thẳng đều.",
    "formula": "Mặt nghiêng: a = g(sinα − k·cosα) = const > 0; Mặt ngang trơn: a = 0",
    "formulaVars": "k: hệ số ma sát trượt",
    "quickTip": "Mặt ngang trơn nhẵn (không ma sát) chắc chắn chuyển động ĐỀU → chỉ có B thỏa mãn!",
    "trapNotes": [
      "Ngược hẳn",
      "Đúng",
      "Sai: mặt ngang trơn không có lực cản",
      "Sai"
    ],
    "solution": "Trên mặt nghiêng vật trượt xuống từ nghỉ nên nhanh dần đều; trên mặt ngang trơn nhẵn không ma sát hợp lực bằng 0 nên chuyển động đều.",
    "pdfWarning": null
  },
  {
    "id": "ch01_011",
    "chapter": "Chương 1: Cơ học",
    "topic": "Định luật Newton & Hợp lực",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch01_newton",
    "question": "Một quả cầu được treo vào một sợi dây. Sợi dây gắn vào đầu cuối của một lò xo đầu kia móc vào trần nhà. Vật nào sau đây không tương tác với quả cầu?",
    "image": null,
    "options": [
      "Trái đất",
      "Lò xo",
      "Sợi dây",
      "Không có vật nào tương tác với quả cầu"
    ],
    "answerIndex": 1,
    "idea": "Quả cầu chỉ chịu lực hấp dẫn của Trái Đất (trọng lực P⃗) và lực căng trực tiếp của sợi dây (T⃗); lò xo không tiếp xúc trực tiếp với quả cầu.",
    "formula": "Tương tác trực tiếp lên quả cầu: P⃗ (Trái đất) + T⃗ (Sợi dây) = 0",
    "formulaVars": "—",
    "quickTip": "Lò xo chỉ kéo sợi dây, không chạm quả cầu → B (PDF tô đỏ D là sai).",
    "trapNotes": [
      "Có tương tác (trọng lực)",
      "Đúng (không tương tác trực tiếp với quả cầu)",
      "Có tương tác (lực căng dây)",
      "PDF TÔ ĐỎ NHẦM D: vô lý vì quả cầu rõ ràng chịu trọng lực và lực căng dây"
    ],
    "solution": "Quả cầu tương tác với Trái Đất (trọng lực) và sợi dây (lực căng), không tương tác trực tiếp với lò xo.",
    "pdfWarning": "[CẦN KIỂM TRA] PDF gốc tô đỏ D là SAI; đáp án đúng là B (Lò xo)."
  },
  {
    "id": "ch01_012",
    "chapter": "Chương 1: Cơ học",
    "topic": "Định luật Newton & Hợp lực",
    "difficulty": "medium",
    "isRepresentative": false,
    "patternGroup": "ch01_newton",
    "question": "Một vật đang chuyển động thẳng đều với vận tốc v₀ thì chịu tác dụng của một lực F⃗ không đổi. Vật sẽ chuyển động ra sao khi chịu lực tác dụng?",
    "image": null,
    "options": [
      "Thẳng nhanh dần đều",
      "Thẳng chậm dần đều",
      "Tròn đều",
      "Không xác định được vì chưa đủ thông tin"
    ],
    "answerIndex": 3,
    "idea": "Đề chỉ nói lực F⃗ không đổi mà KHÔNG cho hướng của F⃗ so với v₀⃗ (cùng chiều, ngược chiều, hay tạo góc α ném xiên).",
    "formula": "a⃗ = F⃗ / m",
    "formulaVars": "—",
    "quickTip": "Không biết góc giữa F⃗ và v₀⃗ thì không thể kết luận thẳng hay cong, nhanh hay chậm → D.",
    "trapNotes": [
      "Chỉ đúng nếu F⃗ cùng chiều v₀⃗",
      "Chỉ đúng nếu F⃗ ngược chiều v₀⃗",
      "Sai (F⃗ không đổi không tạo tròn đều)",
      "Đúng: thiếu thông tin về hướng của F⃗"
    ],
    "solution": "Chưa biết phương chiều của lực F⃗ so với vận tốc v₀⃗ nên chưa xác định được dạng chuyển động.",
    "pdfWarning": null
  },
  {
    "id": "ch01_013",
    "chapter": "Chương 1: Cơ học",
    "topic": "Chuyển động tròn đều",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch01_tron_deu",
    "question": "Động lượng của vật chuyển động tròn đều có tính chất nào?",
    "image": null,
    "options": [
      "Không đổi",
      "Biến đổi phương, độ lớn không đổi",
      "Không biến đổi phương, độ lớn biến đổi",
      "Biến đổi phương và độ lớn"
    ],
    "answerIndex": 1,
    "idea": "Tròn đều có tốc độ v = const (nên độ lớn p = mv không đổi), nhưng hướng tiếp tuyến thay đổi liên tục.",
    "formula": "p⃗ = m·v⃗; |p⃗| = m·v = const",
    "formulaVars": "—",
    "quickTip": "Tròn đều → độ lớn không đổi, phương tiếp tuyến đổi liên tục → B.",
    "trapNotes": [
      "Sai (đây là thẳng đều)",
      "Đúng",
      "Sai",
      "Sai"
    ],
    "solution": "Trong chuyển động tròn đều, độ lớn vận tốc không đổi nhưng phương luôn thay đổi nên động lượng biến đổi phương, độ lớn không đổi.",
    "pdfWarning": null
  },
  {
    "id": "ch01_014",
    "chapter": "Chương 1: Cơ học",
    "topic": "Chuyển động thẳng đều & biến đổi đều",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch01_ly_thuyet_cd",
    "question": "Trong các trường hợp sau, vật chuyển động không có gia tốc?",
    "image": null,
    "options": [
      "Chuyển động nhanh thêm",
      "Chuyển động chậm bớt",
      "Chuyển động đổi hướng",
      "Chuyển động có vận tốc và hướng không thay đổi"
    ],
    "answerIndex": 3,
    "idea": "Gia tốc a⃗ = dv⃗/dt = 0 khi và chỉ khi vector vận tốc v⃗ không đổi cả độ lớn lẫn hướng.",
    "formula": "a⃗ = dv⃗/dt = 0 ⇔ v⃗ = const",
    "formulaVars": "—",
    "quickTip": "Đổi hướng cũng có gia tốc pháp tuyến (hướng tâm) a_n = v²/R ≠ 0! Không có gia tốc phải giữ nguyên cả độ lớn lẫn hướng → D.",
    "trapNotes": [
      "Có gia tốc tiếp tuyến > 0",
      "Có gia tốc tiếp tuyến < 0",
      "Có gia tốc pháp tuyến",
      "Đúng"
    ],
    "solution": "Vật không có gia tốc khi vector vận tốc không đổi cả về độ lớn và hướng.",
    "pdfWarning": null
  },
  {
    "id": "ch01_015",
    "chapter": "Chương 1: Cơ học",
    "topic": "Chuyển động thẳng đều & biến đổi đều",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch01_ly_thuyet_cd",
    "question": "Vật đang chuyển động thẳng nhanh dần đều và có gia tốc a > 0. Làm triệt tiêu gia tốc a = 0. Chuyển động của vật thay đổi như thế nào?",
    "image": null,
    "options": [
      "Ngừng lại",
      "Trở thành đều",
      "Trở thành chậm dần",
      "Chưa biết vì không đủ thông tin"
    ],
    "answerIndex": 1,
    "idea": "Vật đang có vận tốc v ≠ 0, khi triệt tiêu gia tốc (a = 0) thì vận tốc giữ nguyên giá trị tức thời đó mãi ⇒ chuyển động thẳng đều.",
    "formula": "a = 0 ⇒ v = const",
    "formulaVars": "—",
    "quickTip": "a = 0 không phải dừng lại, mà là giữ nguyên vận tốc → chuyển động đều → B.",
    "trapNotes": [
      "Sai (vẫn còn quán tính)",
      "Đúng",
      "Sai",
      "Sai"
    ],
    "solution": "Khi gia tốc triệt tiêu (a = 0), vận tốc của vật không đổi nữa nên chuyển động trở thành thẳng đều.",
    "pdfWarning": null
  },
  {
    "id": "ch01_016",
    "chapter": "Chương 1: Cơ học",
    "topic": "Định luật Newton & Hợp lực",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch01_newton",
    "question": "Xe chuyển động thẳng đều trên đệm không khí trơn nhẵn. Có các lực cân bằng nào tác dụng lên xe?",
    "image": null,
    "options": [
      "Trọng lực",
      "Phản lực của đệm không khí",
      "Trọng lực và lực ma sát",
      "Trọng lực và phản lực của đệm không khí"
    ],
    "answerIndex": 3,
    "idea": "Đệm không khí trơn nhẵn nên bỏ qua ma sát; theo phương thẳng đứng, trọng lực P⃗ cân bằng với phản lực N⃗.",
    "formula": "P⃗ + N⃗ = 0",
    "formulaVars": "—",
    "quickTip": "Trơn nhẵn = không ma sát ⇒ loại C; phải là cặp lực cân bằng ⇒ D.",
    "trapNotes": [
      "Thiếu phản lực",
      "Thiếu trọng lực",
      "Sai (trơn nhẵn không có ma sát)",
      "Đúng"
    ],
    "solution": "Trên đệm không khí trơn nhẵn không có ma sát, chỉ có trọng lực và phản lực cân bằng nhau.",
    "pdfWarning": null
  },
  {
    "id": "ch01_017",
    "chapter": "Chương 1: Cơ học",
    "topic": "Chuyển động tròn đều",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch01_tron_deu",
    "question": "Một chất điểm chuyển động tròn đều trên đường tròn bán kính R. Đặt ω là tốc độ góc, v là vận tốc dài, n là số vòng quay/giây. Độ lớn của gia tốc hướng tâm có biểu thức nào trong các biểu thức cho sau đây?",
    "image": null,
    "options": [
      "R·ω²",
      "v²/R",
      "4π²n²R",
      "Cả 3 biểu thức A, B, C"
    ],
    "answerIndex": 3,
    "idea": "Kiểm tra liên hệ v = ωR và ω = 2πn: a_ht = v²/R = ω²R = (2πn)²R = 4π²n²R.",
    "formula": "a_ht = v²/R = ω²R = 4π²n²R",
    "formulaVars": "ω = 2πn",
    "quickTip": "Cả 3 biểu thức A, B, C đều tương đương nhau → D.",
    "trapNotes": [
      "Đúng nhưng chưa đủ",
      "Đúng nhưng chưa đủ",
      "Đúng nhưng chưa đủ",
      "Đúng: cả 3 đều đúng"
    ],
    "solution": "Vì v = ωR và ω = 2πn nên a_ht = v²/R = ω²R = 4π²n²R.",
    "pdfWarning": null
  },
  {
    "id": "ch01_018",
    "chapter": "Chương 1: Cơ học",
    "topic": "Rơi tự do & Ném ngang/xiên",
    "difficulty": "medium",
    "isRepresentative": true,
    "patternGroup": "ch01_roi_tu_do",
    "question": "Trong 2 giây cuối vật rơi tự do được quãng đường 40 m. Vật được buông rơi từ độ cao nào? Lấy g = 10 m/s²",
    "image": null,
    "options": [
      "22,5 m",
      "45 m",
      "90 m",
      "180 m"
    ],
    "answerIndex": 1,
    "idea": "Gọi t là tổng thời gian rơi: h = ½gt² = 5t². Quãng đường trong 2s cuối là h(t) − h(t − 2) = 40 ⇒ giải tìm t, rồi suy ra h.",
    "formula": "½gt² − ½g(t − 2)² = 40; h = ½gt²",
    "formulaVars": "g = 10 m/s²",
    "quickTip": "5t² − 5(t−2)² = 40 ⇒ 20t − 20 = 40 ⇒ t = 3 s ⇒ h = 5·3² = 45 m → B.",
    "trapNotes": [
      "Sai số",
      "Đúng: t = 3 s ⇒ h = 45 m",
      "Sai số",
      "Sai số"
    ],
    "solution": "5t² − 5(t − 2)² = 40 ⇔ 20t − 20 = 40 ⇔ t = 3 s. Độ cao h = 5·3² = 45 m.",
    "pdfWarning": null
  },
  {
    "id": "ch01_019",
    "chapter": "Chương 1: Cơ học",
    "topic": "Rơi tự do & Ném ngang/xiên",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch01_roi_tu_do",
    "question": "Trong 2 giây cuối vật rơi tự do được quãng đường 40 m. Thời gian rơi của vật từ lúc bắt đầu rơi đến lúc chạm đất là bao nhiêu? Lấy g = 10 m/s².",
    "image": null,
    "options": [
      "1 s",
      "2 s",
      "3 s",
      "4 s"
    ],
    "answerIndex": 2,
    "idea": "Giải phương trình 5t² − 5(t − 2)² = 40 để tìm t.",
    "formula": "½gt² − ½g(t − 2)² = 40",
    "formulaVars": "g = 10 m/s²",
    "quickTip": "20t − 20 = 40 ⇒ t = 3 s → C.",
    "trapNotes": [
      "Sai",
      "Sai",
      "Đúng: 3 s",
      "Sai"
    ],
    "solution": "5t² − 5(t − 2)² = 40 ⇒ t = 3 s.",
    "pdfWarning": null
  },
  {
    "id": "ch01_020",
    "chapter": "Chương 1: Cơ học",
    "topic": "Rơi tự do & Ném ngang/xiên",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch01_roi_tu_do",
    "question": "Hòn đá ném thẳng đứng xuống dưới từ độ cao 75 m so với mặt đất với vận tốc ban đầu v₀ = 10 m/s. Lấy g = 10 m/s², bỏ qua sức cản không khí. Thời gian rơi của hòn đá từ lúc bắt đầu ném đến lúc chạm đất là bao nhiêu?",
    "image": null,
    "options": [
      "1 s",
      "3 s",
      "5 s",
      "7 s"
    ],
    "answerIndex": 1,
    "idea": "Chọn chiều dương hướng xuống: s = v₀t + ½gt² ⇒ 75 = 10t + 5t², giải phương trình bậc 2 lấy nghiệm dương.",
    "formula": "h = v₀·t + ½·g·t²",
    "formulaVars": "h = 75 m, v₀ = 10 m/s, g = 10 m/s²",
    "quickTip": "Casio 580VN: MENU 9 → 2 → 2, nhập 5, 10, -75 → ra t = 3 s → B.",
    "trapNotes": [
      "Sai",
      "Đúng: t = 3 s",
      "Nghiệm âm bị loại đổi dấu",
      "Sai"
    ],
    "solution": "5t² + 10t − 75 = 0 ⇔ t² + 2t − 15 = 0 ⇒ t = 3 s (loại t = −5).",
    "pdfWarning": null
  },
  {
    "id": "ch01_021",
    "chapter": "Chương 1: Cơ học",
    "topic": "Rơi tự do & Ném ngang/xiên",
    "difficulty": "medium",
    "isRepresentative": true,
    "patternGroup": "ch01_nem_xien",
    "question": "Từ độ cao 7,5 m một quả cầu được ném lên xiên góc α = 45° so với phương ngang với vận tốc ban đầu v₀ = 10 m/s. Vị trí chạm đất của quả cầu là:",
    "image": null,
    "options": [
      "5 m",
      "10 m",
      "15 m",
      "20 m"
    ],
    "answerIndex": 2,
    "idea": "Viết phương trình quỹ đạo theo y: y = h + (v₀sinα)t − ½gt² = 0 để tìm thời gian bay t, rồi tính tầm xa L = (v₀cosα)·t.",
    "formula": "y = h + v₀sinα·t − ½gt² = 0; L = v₀cosα·t",
    "formulaVars": "h = 7,5 m, v₀ = 10 m/s, α = 45°, g = 10 m/s²",
    "quickTip": "580VN giải -5t² + 5√2·t + 7.5 = 0 ⇒ t = 1.5√2 s ⇒ L = 5√2 · 1.5√2 = 15 m → C.",
    "trapNotes": [
      "Sai",
      "Sai",
      "Đúng: 15 m",
      "Sai"
    ],
    "solution": "y = 7,5 + 5√2·t − 5t² = 0 ⇒ t = 3√2/2 s. Tầm xa L = 5√2 · (3√2/2) = 15 m.",
    "pdfWarning": null
  },
  {
    "id": "ch01_022",
    "chapter": "Chương 1: Cơ học",
    "topic": "Rơi tự do & Ném ngang/xiên",
    "difficulty": "medium",
    "isRepresentative": false,
    "patternGroup": "ch01_nem_xien",
    "question": "Từ một đỉnh tháp cao H = 25 m người ta ném một hòn đá lên phía trên với vận tốc v₀ = 15 m/s theo phương hợp với phương nằm ngang một góc α = 30°. Thời gian chuyển động của hòn đá là bao nhiêu?",
    "image": null,
    "options": [
      "1,1 s",
      "2,1 s",
      "3,1 s",
      "4,1 s"
    ],
    "answerIndex": 2,
    "idea": "Chạm đất khi y = H + (v₀sinα)t − ½gt² = 0. Giải phương trình bậc 2 tìm nghiệm dương t.",
    "formula": "25 + 15·sin30°·t − 5t² = 0",
    "formulaVars": "H = 25 m, v₀ = 15 m/s, α = 30°, g = 10 m/s²",
    "quickTip": "580VN (MENU 9-2-2): -5, 7.5, 25 ⇒ t = 3,11 s ≈ 3,1 s → C.",
    "trapNotes": [
      "Sai",
      "Sai",
      "Đúng: 3,11 s ≈ 3,1 s",
      "Sai"
    ],
    "solution": "−5t² + 7,5t + 25 = 0 ⇒ t ≈ 3,11 s ≈ 3,1 s.",
    "pdfWarning": null
  },
  {
    "id": "ch01_023",
    "chapter": "Chương 1: Cơ học",
    "topic": "Rơi tự do & Ném ngang/xiên",
    "difficulty": "medium",
    "isRepresentative": false,
    "patternGroup": "ch01_nem_xien",
    "question": "Từ một đỉnh tháp cao H = 25 m người ta ném một hòn đá lên phía trên với vận tốc v₀ = 15 m/s theo phương hợp với phương nằm ngang một góc α = 30°. Khoảng cách từ chân tháp đến chỗ rơi của hòn đá?",
    "image": null,
    "options": [
      "30,3 m",
      "40,3 m",
      "50,3 m",
      "60,3 m"
    ],
    "answerIndex": 1,
    "idea": "Từ thời gian t ≈ 3,1 s ở câu 22, nhân với vận tốc ngang v₀cosα để ra tầm xa L.",
    "formula": "L = v₀·cosα · t",
    "formulaVars": "v₀ = 15 m/s, α = 30°, t ≈ 3,1 s",
    "quickTip": "15 * cos(30) * 3.1 = 40,27 m ≈ 40,3 m → B.",
    "trapNotes": [
      "Sai",
      "Đúng: 40,3 m",
      "Sai",
      "Sai"
    ],
    "solution": "L = 15·cos30°·3,1 ≈ 40,3 m.",
    "pdfWarning": null
  },
  {
    "id": "ch01_024",
    "chapter": "Chương 1: Cơ học",
    "topic": "Động lực học hệ vật & Ma sát",
    "difficulty": "hard",
    "isRepresentative": true,
    "patternGroup": "ch01_he_vat_ma_sat",
    "question": "Cho hệ như hình vẽ: m_A = 5 kg; m_B = 2 kg; α = 30°; k = 0,1. Gia tốc của chuyển động có giá trị bằng bao nhiêu?",
    "image": "assets/ch01_cau24.png",
    "options": [
      "0,1 m/s²",
      "0,2 m/s²",
      "0,3 m/s²",
      "0,4 m/s²"
    ],
    "answerIndex": 0,
    "idea": "m_A trên mặt phẳng nghiêng nối dây qua ròng rọc với m_B treo thẳng đứng. Hợp lực kéo hệ đi xuống mặt nghiêng là P_A·sinα − F_ms − P_B, chia cho tổng khối lượng (m_A + m_B).",
    "formula": "a = (m_A·g·sinα − k·m_A·g·cosα − m_B·g) / (m_A + m_B)",
    "formulaVars": "m_A = 5 kg, m_B = 2 kg, α = 30°, k = 0,1, g = 10 m/s²",
    "quickTip": "Bấm 580VN: (5*10*sin(30) - 0.1*5*10*cos(30) - 2*10) / 7 = 0.096 ≈ 0,1 m/s² → A.",
    "trapNotes": [
      "Đúng: 0,096 ≈ 0,1 m/s²",
      "Sai số",
      "Sai số",
      "Sai số"
    ],
    "solution": "P_Ax = 5·10·0,5 = 25 N; F_ms = 0,1·5·10·cos30° ≈ 4,33 N; P_B = 20 N. a = (25 − 4,33 − 20)/7 ≈ 0,1 m/s².",
    "pdfWarning": null
  },
  {
    "id": "ch01_025",
    "chapter": "Chương 1: Cơ học",
    "topic": "Động lực học hệ vật & Ma sát",
    "difficulty": "medium",
    "isRepresentative": true,
    "patternGroup": "ch01_he_vat_ma_sat",
    "question": "Một vật có khối lượng m = 20 kg được kéo trượt trên một mặt sàn nằm ngang bởi một lực F hợp với phương ngang một góc α = 60° hướng lên. Cho biết hệ số ma sát trượt giữa vật và mặt sàn là k = 0,1. Cho g = 10 m/s², độ lớn lực F = 40 N. Độ lớn gia tốc của vật là bao nhiêu?",
    "image": null,
    "options": [
      "0,17 m/s²",
      "0,27 m/s²",
      "0,37 m/s²",
      "0,47 m/s²"
    ],
    "answerIndex": 0,
    "idea": "Chiếu lên Oy tìm phản lực N = mg − F·sinα (vì F hướng lên làm giảm áp lực lên sàn!). Sau đó tính F_ms = k·N và chiếu lên Ox: a = (F·cosα − F_ms)/m.",
    "formula": "N = mg − F·sinα; a = (F·cosα − k·N) / m",
    "formulaVars": "m = 20 kg, F = 40 N, α = 60°, k = 0,1, g = 10 m/s²",
    "quickTip": "Bấm 580VN: (40*cos(60) - 0.1*(200 - 40*sin(60))) / 20 = 0.173 ≈ 0,17 m/s² → A.",
    "trapNotes": [
      "Đúng: 0,17 m/s²",
      "Sai số",
      "Sai số",
      "Sai số"
    ],
    "solution": "N = 200 − 40·sin60° = 165,36 N; F_ms = 16,54 N. a = (40·0,5 − 16,54)/20 ≈ 0,17 m/s².",
    "pdfWarning": null
  },
  {
    "id": "ch01_026",
    "chapter": "Chương 1: Cơ học",
    "topic": "Động lực học hệ vật & Ma sát",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch01_he_vat_ma_sat",
    "question": "Một vật có khối lượng m = 20 kg được kéo trượt trên một mặt sàn nằm ngang bởi một lực F hợp với phương ngang một góc α = 60° hướng lên. Cho biết hệ số ma sát trượt giữa vật và mặt sàn là k = 0,1. Cho g = 10 m/s², độ lớn lực F = 40 N. Độ lớn của phản lực của mặt sàn lên vật là bao nhiêu?",
    "image": null,
    "options": [
      "170,36 N",
      "165,36 N",
      "175,36 N",
      "180,36 N"
    ],
    "answerIndex": 1,
    "idea": "Chiếu theo phương thẳng đứng Oy: N + F·sinα − P = 0 ⇒ N = mg − F·sinα.",
    "formula": "N = m·g − F·sinα",
    "formulaVars": "m = 20 kg, g = 10 m/s², F = 40 N, α = 60°",
    "quickTip": "Bấm 200 - 40*sin(60) = 165,36 N → B.",
    "trapNotes": [
      "Sai",
      "Đúng: 165,36 N",
      "Sai",
      "Sai"
    ],
    "solution": "N = 20·10 − 40·sin60° = 200 − 20√3 ≈ 165,36 N.",
    "pdfWarning": null
  },
  {
    "id": "ch01_027",
    "chapter": "Chương 1: Cơ học",
    "topic": "Rơi tự do & Ném ngang/xiên",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch01_nem_xien",
    "question": "Từ một sân thượng cao 20 m của một tòa nhà người ta ném một hòn sỏi theo phương ngang với vận tốc ban đầu là 4 m/s. Cho g = 10 m/s², chọn gốc tọa độ tại nơi ném hòn sỏi. Tầm xa cực đại mà hòn sỏi đạt được là:",
    "image": null,
    "options": [
      "5 m",
      "6 m",
      "7 m",
      "8 m"
    ],
    "answerIndex": 3,
    "idea": "Ném ngang: thời gian rơi t = √(2h/g), tầm xa L = v₀·t.",
    "formula": "L = v₀ · √(2h / g)",
    "formulaVars": "h = 20 m, v₀ = 4 m/s, g = 10 m/s²",
    "quickTip": "t = √(40/10) = 2 s ⇒ L = 4 · 2 = 8 m → D.",
    "trapNotes": [
      "Sai",
      "Sai",
      "Sai",
      "Đúng: 8 m"
    ],
    "solution": "t = √(2·20/10) = 2 s ⇒ L = 4·2 = 8 m.",
    "pdfWarning": null
  },
  {
    "id": "ch01_028",
    "chapter": "Chương 1: Cơ học",
    "topic": "Rơi tự do & Ném ngang/xiên",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch01_nem_xien",
    "question": "Từ một sân thượng cao 20 m của một tòa nhà người ta ném một hòn sỏi theo phương ngang với vận tốc ban đầu là 4 m/s. Cho g = 10 m/s², chọn gốc tọa độ tại nơi ném hòn sỏi. Thời gian hòn sỏi chuyển động từ lúc bắt đầu ném cho đến khi chạm đất là:",
    "image": null,
    "options": [
      "2 s",
      "3 s",
      "4 s",
      "5 s"
    ],
    "answerIndex": 0,
    "idea": "Ném ngang có thời gian rơi giống hệt thả rơi tự do từ độ cao h: t = √(2h/g).",
    "formula": "t = √(2h / g)",
    "formulaVars": "h = 20 m, g = 10 m/s²",
    "quickTip": "√(2·20/10) = 2 s → A.",
    "trapNotes": [
      "Đúng: 2 s",
      "Sai",
      "Sai",
      "Sai"
    ],
    "solution": "t = √(2·20/10) = 2 s.",
    "pdfWarning": null
  },
  {
    "id": "ch01_029",
    "chapter": "Chương 1: Cơ học",
    "topic": "Động lượng & Va chạm",
    "difficulty": "easy",
    "isRepresentative": true,
    "patternGroup": "ch01_dong_luong",
    "question": "Quả bóng có khối lượng m = 200 g đang bay ngang với vận tốc v₁ = 6 m/s thì đập vuông góc vào một bức tường thẳng đứng bay ngược trở lại theo phương vuông góc với tường với vận tốc v₂ = 4 m/s. Độ biến thiên động lượng của quả bóng là bao nhiêu?",
    "image": null,
    "options": [
      "1 kg·m/s",
      "2 kg·m/s",
      "3 kg·m/s",
      "4 kg·m/s"
    ],
    "answerIndex": 1,
    "idea": "Bật ngược lại nên v₂ mang dấu âm (−4 m/s)! Độ lớn độ biến thiên động lượng |Δp| = m·|v₂ − v₁| = m·(v₁ + v₂).",
    "formula": "|Δp| = |m·v₂ − m·v₁|",
    "formulaVars": "m = 0,2 kg, v₁ = 6 m/s, v₂ = −4 m/s",
    "quickTip": "Ngược chiều thì CỘNG tốc độ: 0,2 · (6 + 4) = 2 kg·m/s → B (đừng trừ ra 0,4!).",
    "trapNotes": [
      "Sai",
      "Đúng: 2 kg·m/s",
      "Sai",
      "Sai"
    ],
    "solution": "Chọn chiều dương là chiều bay vào: Δp = 0,2·(−4) − 0,2·6 = −2 kg·m/s ⇒ độ lớn 2 kg·m/s.",
    "pdfWarning": null
  },
  {
    "id": "ch01_030",
    "chapter": "Chương 1: Cơ học",
    "topic": "Chuyển động tròn đều",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch01_tron_deu",
    "question": "Một đĩa quay đều quanh trục qua tâm O, với vận tốc quay 300 vòng trong một phút. Vận tốc góc của chuyển động là bao nhiêu?",
    "image": null,
    "options": [
      "11,4 rad/s",
      "21,4 rad/s",
      "31,4 rad/s",
      "41,4 rad/s"
    ],
    "answerIndex": 2,
    "idea": "Đổi 300 vòng/phút sang vòng/giây (chia 60), rồi nhân 2π để ra rad/s.",
    "formula": "ω = (N / t) · 2π",
    "formulaVars": "N = 300 vòng, t = 60 s",
    "quickTip": "300/60 = 5 vòng/s ⇒ ω = 5·2π = 10π ≈ 31,4 rad/s → C.",
    "trapNotes": [
      "Sai",
      "Sai",
      "Đúng: 31,4 rad/s",
      "Sai"
    ],
    "solution": "ω = (300/60)·2π = 10π ≈ 31,4 rad/s.",
    "pdfWarning": null
  },
  {
    "id": "ch01_031",
    "chapter": "Chương 1: Cơ học",
    "topic": "Chuyển động tròn đều",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch01_tron_deu",
    "question": "Một đĩa quay đều quanh trục qua tâm O, với vận tốc quay 300 vòng trong một phút. Cho g = 10 m/s². Vận tốc dài của một điểm trên đĩa cách tâm 10 cm là:",
    "image": null,
    "options": [
      "3,14 m/s",
      "4,14 m/s",
      "5,14 m/s",
      "6,14 m/s"
    ],
    "answerIndex": 0,
    "idea": "Từ ω = 31,4 rad/s (câu 30) và R = 10 cm = 0,1 m, tính v = ω·R.",
    "formula": "v = ω · R",
    "formulaVars": "ω = 10π ≈ 31,4 rad/s, R = 0,1 m",
    "quickTip": "31,4 × 0,1 = 3,14 m/s → A.",
    "trapNotes": [
      "Đúng: 3,14 m/s",
      "Sai",
      "Sai",
      "Sai"
    ],
    "solution": "v = 31,4 · 0,1 = 3,14 m/s.",
    "pdfWarning": null
  },
  {
    "id": "ch01_032",
    "chapter": "Chương 1: Cơ học",
    "topic": "Động lực học hệ vật & Ma sát",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch01_he_vat_ma_sat",
    "question": "Vật có khối lượng m = 24 kg được giữ yên trên mặt phẳng nghiêng bởi một sợi dây song song với mặt phẳng nghiêng như hình vẽ. Biết góc nghiêng α = 45°; g = 10 m/s², ma sát là không đáng kể. Lực căng dây có giá trị bằng bao nhiêu?",
    "image": "assets/ch01_cau32.png",
    "options": [
      "100√2 N",
      "110√2 N",
      "120√2 N",
      "130√2 N"
    ],
    "answerIndex": 2,
    "idea": "Vật đứng yên trên mặt nghiêng không ma sát ⇒ lực căng dây T cân bằng với thành phần trọng lực trượt xuống P·sinα.",
    "formula": "T = m·g·sinα",
    "formulaVars": "m = 24 kg, g = 10 m/s², α = 45°",
    "quickTip": "24 · 10 · (√2/2) = 120√2 N → C.",
    "trapNotes": [
      "Sai",
      "Sai",
      "Đúng: 120√2 N",
      "Sai"
    ],
    "solution": "T = mg·sin45° = 24·10·(√2/2) = 120√2 N.",
    "pdfWarning": null
  },
  {
    "id": "ch01_033",
    "chapter": "Chương 1: Cơ học",
    "topic": "Rơi tự do & Ném ngang/xiên",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch01_nem_xien",
    "question": "Một vật được ném xiên góc từ mặt đất lên trên với vận tốc đầu v₀ = 30 m/s, góc ném nghiêng α = 45°. Cho g = 10 m/s². Độ cao cực đại vật đạt được là:",
    "image": null,
    "options": [
      "12,5 m",
      "22,5 m",
      "32,5 m",
      "42,5 m"
    ],
    "answerIndex": 1,
    "idea": "Dùng công thức độ cao cực đại ném xiên từ mặt đất: H_max = (v₀·sinα)² / (2g).",
    "formula": "H_max = (v₀² · sin²α) / (2g)",
    "formulaVars": "v₀ = 30 m/s, α = 45°, g = 10 m/s²",
    "quickTip": "30² · 0,5 / 20 = 450 / 20 = 22,5 m → B.",
    "trapNotes": [
      "Sai",
      "Đúng: 22,5 m",
      "Sai",
      "Sai"
    ],
    "solution": "H_max = 30²·sin²45° / (2·10) = 900·0,5 / 20 = 22,5 m.",
    "pdfWarning": null
  },
  {
    "id": "ch01_034",
    "chapter": "Chương 1: Cơ học",
    "topic": "Rơi tự do & Ném ngang/xiên",
    "difficulty": "medium",
    "isRepresentative": false,
    "patternGroup": "ch01_roi_tu_do",
    "question": "Từ một đỉnh một tòa nhà người ta thả rơi một vật. Một giây sau ở tầng thấp hơn 10 m người ta thả rơi vật thứ hai. Cho g = 10 m/s². Hai vật sẽ gặp nhau sau khi vật thứ nhất được thả rơi bao lâu?",
    "image": null,
    "options": [
      "1 s",
      "1,5 s",
      "2 s",
      "2,5 s"
    ],
    "answerIndex": 1,
    "idea": "Chọn gốc tại đỉnh tòa nhà, chiều dương hướng xuống: x₁ = ½gt², vật 2 thả sau 1s tại x₀ = 10 m nên x₂ = 10 + ½g(t − 1)². Cho x₁ = x₂.",
    "formula": "5t² = 10 + 5(t − 1)²",
    "formulaVars": "g = 10 m/s²",
    "quickTip": "5t² = 10 + 5t² − 10t + 5 ⇒ 10t = 15 ⇒ t = 1,5 s → B.",
    "trapNotes": [
      "Sai",
      "Đúng: 1,5 s",
      "Sai",
      "Sai"
    ],
    "solution": "5t² = 10 + 5(t − 1)² ⇔ 10t = 15 ⇔ t = 1,5 s.",
    "pdfWarning": null
  },
  {
    "id": "ch01_035",
    "chapter": "Chương 1: Cơ học",
    "topic": "Rơi tự do & Ném ngang/xiên",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch01_nem_xien",
    "question": "Tại cùng một thời điểm một vật được thả rơi tự do và một vật khác được ném ngang với vận tốc v₀⃗ tại một độ cao h. Bỏ qua lực cản không khí. Khoảng cách của hai vật khi chạm đất được cho bởi biểu thức nào?",
    "image": null,
    "options": [
      "v₀√(2h/g)",
      "√(1 + v₀²/(2gh))",
      "v₀ / √(2gh)",
      "√(v₀² + 2gh) / g"
    ],
    "answerIndex": 0,
    "idea": "Hai vật chạm đất cùng lúc sau t = √(2h/g). Vật rơi tự do đi ngang = 0, vật ném ngang đi được tầm xa L = v₀·t.",
    "formula": "d = L = v₀ · √(2h / g)",
    "formulaVars": "v₀: vận tốc ném ngang, h: độ cao",
    "quickTip": "Xét thứ nguyên: chỉ có A cho ra đơn vị mét (m/s · s = m)! Loại ngay B, C (không thứ nguyên) và D (s) → A.",
    "trapNotes": [
      "Đúng: đơn vị mét",
      "Sai thứ nguyên",
      "Sai thứ nguyên",
      "Sai thứ nguyên (ra giây)"
    ],
    "solution": "Khoảng cách giữa hai vật khi chạm đất chính là tầm xa vật ném ngang: L = v₀√(2h/g).",
    "pdfWarning": null
  },
  {
    "id": "ch01_036",
    "chapter": "Chương 1: Cơ học",
    "topic": "Rơi tự do & Ném ngang/xiên",
    "difficulty": "hard",
    "isRepresentative": false,
    "patternGroup": "ch01_nem_xien",
    "question": "Từ một đỉnh tháp cao H = 25 m người ta ném một hòn đá lên phía trên với vận tốc v₀ = 15 m/s theo phương hợp với phương nằm ngang một góc α = 30°. Vận tốc của hòn đá lúc chạm đất là bao nhiêu?",
    "image": null,
    "options": [
      "23,4 m/s",
      "24,5 m/s",
      "25,6 m/s",
      "26,9 m/s"
    ],
    "answerIndex": 3,
    "idea": "Dùng bảo toàn cơ năng (nhanh nhất!): ½mv² = ½mv₀² + mgH ⇒ v = √(v₀² + 2gH), không phụ thuộc góc ném!",
    "formula": "v = √(v₀² + 2gH)",
    "formulaVars": "v₀ = 15 m/s, g = 10 m/s², H = 25 m",
    "quickTip": "Mẹo 5 giây không cần tìm t: √(15² + 2*10*25) = √725 = 26,93 ≈ 26,9 m/s → D!",
    "trapNotes": [
      "Sai",
      "Sai",
      "Sai",
      "Đúng: 26,9 m/s"
    ],
    "solution": "Áp dụng bảo toàn cơ năng: v = √(v₀² + 2gH) = √(15² + 2·10·25) = √725 ≈ 26,9 m/s.",
    "pdfWarning": null
  },
  {
    "id": "ch01_037",
    "chapter": "Chương 1: Cơ học",
    "topic": "Động lực học hệ vật & Ma sát",
    "difficulty": "medium",
    "isRepresentative": false,
    "patternGroup": "ch01_he_vat_ma_sat",
    "question": "Hai vật có khối lượng m₁ = 2 kg; m₂ = 3 kg được nối với nhau bằng một sợi dây và được đặt trên mặt bàn nằm ngang. Dùng một sợi dây khác vắt qua một ròng rọc, một đầu dây buộc vào m₂ và đầu kia buộc vào một vật thứ ba có khối lượng m₃. Hệ vật chuyển động với gia tốc a = 2 m/s². Coi ma sát không đáng kể, bỏ qua khối lượng của dây và ròng rọc, lấy g = 10 m/s². Vật m₃ có khối lượng bằng bao nhiêu?",
    "image": "assets/ch01_cau37.png",
    "options": [
      "0,25 kg",
      "1,25 kg",
      "2,25 kg",
      "3,25 kg"
    ],
    "answerIndex": 1,
    "idea": "Chỉ có trọng lực P₃ kéo cả hệ 3 vật (m₁ + m₂ + m₃) chuyển động vì m₁, m₂ nằm ngang không ma sát.",
    "formula": "a = (m₃ · g) / (m₁ + m₂ + m₃)",
    "formulaVars": "m₁ = 2 kg, m₂ = 3 kg, a = 2 m/s², g = 10 m/s²",
    "quickTip": "10·m₃ / (5 + m₃) = 2 ⇒ 10m₃ = 10 + 2m₃ ⇒ 8m₃ = 10 ⇒ m₃ = 1,25 kg → B.",
    "trapNotes": [
      "Sai",
      "Đúng: 1,25 kg",
      "Sai",
      "Sai"
    ],
    "solution": "m₃·g = (m₁ + m₂ + m₃)·a ⇒ 10m₃ = (5 + m₃)·2 ⇒ m₃ = 1,25 kg.",
    "pdfWarning": null
  },
  {
    "id": "ch01_038",
    "chapter": "Chương 1: Cơ học",
    "topic": "Động lượng & Va chạm",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch01_dong_luong",
    "question": "Xe chở đầy cát có khối lượng M = 20 kg chuyển động không ma sát với vận tốc v₁ = 3,3 m/s trên mặt đường nằm ngang. Một quả cầu có khối lượng m = 2 kg bay theo chiều ngược lại với vận tốc nằm ngang v₂ = 11 m/s. Sau khi gặp xe quả cầu ngập vào trong cát. Hỏi vận tốc sau của xe bằng bao nhiêu?",
    "image": null,
    "options": [
      "1 m/s",
      "2 m/s",
      "3 m/s",
      "4 m/s"
    ],
    "answerIndex": 1,
    "idea": "Va chạm mềm theo phương ngang: bảo toàn động lượng M·v₁ + m·v₂ = (M + m)·V (nhớ v₂ ngược chiều nên lấy dấu âm!).",
    "formula": "V = (M·v₁ − m·|v₂|) / (M + m)",
    "formulaVars": "M = 20 kg, v₁ = 3,3 m/s, m = 2 kg, |v₂| = 11 m/s",
    "quickTip": "(20*3.3 - 2*11) / 22 = (66 - 22)/22 = 44/22 = 2 m/s → B.",
    "trapNotes": [
      "Sai",
      "Đúng: 2 m/s",
      "Sai",
      "Bẫy dấu cộng (66+22)/22 = 4"
    ],
    "solution": "V = (20·3,3 − 2·11)/(20 + 2) = 44/22 = 2 m/s.",
    "pdfWarning": null
  },
  {
    "id": "ch01_039",
    "chapter": "Chương 1: Cơ học",
    "topic": "Mômen quán tính vật rắn",
    "difficulty": "easy",
    "isRepresentative": true,
    "patternGroup": "ch01_momen_quan_tinh",
    "question": "Thanh kim loại đồng chất khối lượng m = 2,4 kg quay quanh trục đi qua trung điểm của thanh, chiều dài thanh là 2 m. Mômen quán tính của thanh là bao nhiêu?",
    "image": null,
    "options": [
      "0,2 kg·m²",
      "0,4 kg·m²",
      "0,6 kg·m²",
      "0,8 kg·m²"
    ],
    "answerIndex": 3,
    "idea": "Thanh đồng chất quay quanh trục vuông góc qua trung điểm: I = mL² / 12.",
    "formula": "I = (1/12) · m · L²",
    "formulaVars": "m = 2,4 kg, L = 2 m",
    "quickTip": "2,4 · 2² / 12 = 0,8 kg·m² → D.",
    "trapNotes": [
      "Sai",
      "Sai",
      "Sai",
      "Đúng: 0,8 kg·m²"
    ],
    "solution": "I = mL²/12 = 2,4·2²/12 = 0,8 kg·m².",
    "pdfWarning": null
  },
  {
    "id": "ch01_040",
    "chapter": "Chương 1: Cơ học",
    "topic": "Mômen quán tính vật rắn",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch01_momen_quan_tinh",
    "question": "Đĩa tròn đồng chất có khối lượng m = 4 kg bán kính R = 50 cm quay xung quanh trục đi qua tâm của đĩa. Mômen quán tính của đĩa là bao nhiêu?",
    "image": null,
    "options": [
      "0,3 kg·m²",
      "0,5 kg·m²",
      "0,7 kg·m²",
      "0,9 kg·m²"
    ],
    "answerIndex": 1,
    "idea": "Đĩa tròn (trụ đặc) quay quanh trục qua tâm: I = ½·m·R² (nhớ đổi R = 50 cm = 0,5 m).",
    "formula": "I = ½ · m · R²",
    "formulaVars": "m = 4 kg, R = 0,5 m",
    "quickTip": "0,5 · 4 · 0,5² = 0,5 kg·m² → B.",
    "trapNotes": [
      "Sai",
      "Đúng: 0,5 kg·m²",
      "Sai",
      "Sai"
    ],
    "solution": "I = ½·4·(0,5)² = 0,5 kg·m².",
    "pdfWarning": null
  },
  {
    "id": "ch01_041",
    "chapter": "Chương 1: Cơ học",
    "topic": "Mômen quán tính vật rắn",
    "difficulty": "medium",
    "isRepresentative": false,
    "patternGroup": "ch01_momen_quan_tinh",
    "question": "Xem Trái Đất là quả cầu đặc có bán kính R = 6400 km, có khối lượng riêng trung bình D = 5,5·10³ kg/m³. Mômen quán tính của Trái Đất là bao nhiêu?",
    "image": null,
    "options": [
      "7,89·10³⁴ kg·m²",
      "8,89·10³⁴ kg·m²",
      "9,89·10³⁴ kg·m²",
      "10,89·10³⁴ kg·m²"
    ],
    "answerIndex": 2,
    "idea": "Quả cầu đặc: I = (2/5)·m·R², với khối lượng m = D·V = D·(4/3)πR³ ⇒ I = (8/15)·π·D·R⁵.",
    "formula": "I = (2/5)·m·R² = (8/15)·π·D·R⁵",
    "formulaVars": "R = 6400 km = 6,4·10⁶ m, D = 5,5·10³ kg/m³",
    "quickTip": "Tính ra 9,89·10³⁷ kg·m²; PDF đánh máy nhầm bậc 10³⁴ nên chọn C (9,89·10³⁴) theo đáp án PDF.",
    "trapNotes": [
      "Sai phần số",
      "Sai phần số",
      "Đáp án PDF chọn C (9,89·10³⁴, lỗi số mũ từ 10³⁷)",
      "Sai phần số"
    ],
    "solution": "I = (8/15)·π·5,5·10³·(6,4·10⁶)⁵ ≈ 9,89·10³⁷ kg·m² (PDF ghi 9,89·10³⁴ kg·m²).",
    "pdfWarning": "[CẦN KIỂM TRA] Đáp án đúng theo SI (R = 6,4·10⁶ m) là 9,89·10³⁷ kg·m²; cả 4 phương án trong PDF đều in nhầm thành 10³⁴ (do thay nhầm R = 6,4·10⁵ m)."
  },
  {
    "id": "ch01_042",
    "chapter": "Chương 1: Cơ học",
    "topic": "Rơi tự do & Ném ngang/xiên",
    "difficulty": "easy",
    "isRepresentative": false,
    "patternGroup": "ch01_roi_tu_do",
    "question": "Một vật được ném lên thẳng đứng từ vị trí cách mặt đất 30 m với vận tốc đầu v₀ = 5 m/s. Lấy g = 10 m/s². Bỏ qua sức cản không khí. Vận tốc của vật lúc chạm đất là bao nhiêu?",
    "image": null,
    "options": [
      "10 m/s",
      "15 m/s",
      "20 m/s",
      "25 m/s"
    ],
    "answerIndex": 3,
    "idea": "Dùng bảo toàn cơ năng hoặc v² − v₀² = 2gh để tìm trực tiếp vận tốc chạm đất không cần tìm t.",
    "formula": "v = √(v₀² + 2gh)",
    "formulaVars": "v₀ = 5 m/s, g = 10 m/s², h = 30 m",
    "quickTip": "√(5² + 2·10·30) = √625 = 25 m/s → D.",
    "trapNotes": [
      "Sai",
      "Sai",
      "Sai",
      "Đúng: 25 m/s"
    ],
    "solution": "v = √(5² + 2·10·30) = √625 = 25 m/s.",
    "pdfWarning": null
  }
]);
