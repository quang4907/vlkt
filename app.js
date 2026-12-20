(function () {
  const STORAGE_KEY = "vlkt_24h_progress_v1";
  const allQuestions = Array.isArray(window.QUIZ_DATA) ? window.QUIZ_DATA : [];
  const allFlashcards = Array.isArray(window.FLASHCARDS) ? window.FLASHCARDS : [];

  const defaultState = {
    dark: false,
    assistMode: "scaffold", // scaffold | step | exam
    records: {}, // id -> { status: 'solo_ok' | 'assisted_ok' | 'wrong', attempts: number }
    retryIds: [],
    wrongIds: [],
    starredIds: [],
    fcStatus: {} // fcId -> 'known' | 'review'
  };

  let state = loadState();
  let filteredList = [];
  let currentIdx = 0;
  let currentShuffledOpts = null; // { map: [origIdx...], ansIdx: number }
  let stepOpened = { idea: false, formula: false };
  let answeredCurrent = false;

  // Exam state
  let examState = { active: false, items: [], answers: {}, timerId: null, secLeft: 0 };
  // Flashcard state
  let fcFiltered = [];
  let fcIdx = 0;
  let fcFlipped = false;

  function loadState() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (!raw) return structuredClone(defaultState);
      return { ...structuredClone(defaultState), ...JSON.parse(raw) };
    } catch {
      return structuredClone(defaultState);
    }
  }

  function saveState() {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
    updateTopBadge();
  }

  function updateTopBadge() {
    const solo = Object.values(state.records).filter(r => r.status === "solo_ok").length;
    const assisted = Object.values(state.records).filter(r => r.status === "assisted_ok").length;
    document.getElementById("statsBadge").textContent =
      `Nạp: ${allQuestions.length} câu | Tự làm: ${solo} | Có phao: ${assisted}`;
  }

  // Theme
  function applyTheme() {
    document.body.classList.toggle("dark", !!state.dark);
    document.getElementById("themeToggle").textContent = state.dark ? "☀️" : "🌙";
  }
  document.getElementById("themeToggle").addEventListener("click", () => {
    state.dark = !state.dark;
    applyTheme();
    saveState();
  });

  // Tabs
  document.querySelectorAll(".tab-btn").forEach(btn => {
    btn.addEventListener("click", () => {
      document.querySelectorAll(".tab-btn").forEach(b => b.classList.remove("active"));
      document.querySelectorAll(".tab-panel").forEach(p => p.classList.remove("active"));
      btn.classList.add("active");
      document.getElementById("tab-" + btn.dataset.tab).classList.add("active");
      if (btn.dataset.tab === "stats") renderStats();
      if (btn.dataset.tab === "flashcards") renderFlashcard();
    });
  });

  // Populate chapter dropdowns
  function initFilters() {
    const chapters = [...new Set(allQuestions.map(q => q.chapter))];
    const chSel = document.getElementById("chapterFilter");
    const fcSel = document.getElementById("fcChapterFilter");
    chapters.forEach(ch => {
      const opt = document.createElement("option");
      opt.value = ch;
      opt.textContent = ch;
      chSel.appendChild(opt);
    });
    const fcChapters = [...new Set(allFlashcards.map(c => c.chapter))];
    fcChapters.forEach(ch => {
      const opt = document.createElement("option");
      opt.value = ch;
      opt.textContent = ch;
      fcSel.appendChild(opt);
    });
  }

  // Assist mode pills
  document.querySelectorAll(".pill[data-assist]").forEach(btn => {
    btn.addEventListener("click", () => {
      state.assistMode = btn.dataset.assist;
      document.querySelectorAll(".pill[data-assist]").forEach(b => b.classList.remove("active"));
      btn.classList.add("active");
      if (state.assistMode === "scaffold") {
        document.getElementById("groupPatternChk").checked = true;
      }
      saveState();
      applyFilters(false);
    });
  });

  ["chapterFilter", "quickFilter", "groupPatternChk", "shuffleQChk", "shuffleOptChk"].forEach(id => {
    document.getElementById(id).addEventListener("change", () => applyFilters(true));
  });

  function applyFilters(resetIndex = true) {
    const ch = document.getElementById("chapterFilter").value;
    const qf = document.getElementById("quickFilter").value;
    const groupPat = document.getElementById("groupPatternChk").checked;
    const shuffleQ = document.getElementById("shuffleQChk").checked;

    let list = allQuestions.filter(q => {
      if (ch !== "all" && q.chapter !== ch) return false;
      if (qf === "rep" && !q.isRepresentative) return false;
      if (qf === "retry" && !state.retryIds.includes(q.id)) return false;
      if (qf === "wrong" && !state.wrongIds.includes(q.id)) return false;
      if (qf === "starred" && !state.starredIds.includes(q.id)) return false;
      if (qf === "warning" && !q.pdfWarning) return false;
      return true;
    });

    if (shuffleQ) {
      list = [...list].sort(() => Math.random() - 0.5);
    } else if (groupPat) {
      list = [...list].sort((a, b) => {
        if (a.chapter !== b.chapter) return a.chapter.localeCompare(b.chapter);
        if (a.patternGroup !== b.patternGroup) return (a.patternGroup || "").localeCompare(b.patternGroup || "");
        return (b.isRepresentative ? 1 : 0) - (a.isRepresentative ? 1 : 0);
      });
    }

    filteredList = list;
    if (resetIndex) currentIdx = 0;
    if (currentIdx >= filteredList.length) currentIdx = Math.max(0, filteredList.length - 1);
    renderQuestion();
  }

  function renderQuestion() {
    const emptyEl = document.getElementById("emptyPractice");
    const cardEl = document.getElementById("questionCard");
    if (!filteredList.length) {
      emptyEl.classList.remove("hidden");
      cardEl.classList.add("hidden");
      return;
    }
    emptyEl.classList.add("hidden");
    cardEl.classList.remove("hidden");

    const q = filteredList[currentIdx];
    answeredCurrent = false;
    stepOpened = { idea: false, formula: false };

    document.getElementById("qCounter").textContent = `Câu ${currentIdx + 1} / ${filteredList.length} (${q.id})`;
    document.getElementById("qChapter").textContent = q.chapter;
    document.getElementById("qTopic").textContent = q.topic || "";
    const diffMap = { easy: "Dễ", medium: "TB", hard: "Khó" };
    document.getElementById("qDiff").textContent = diffMap[q.difficulty] || q.difficulty;
    document.getElementById("qRepBadge").classList.toggle("hidden", !q.isRepresentative);
    document.getElementById("qWarnBadge").classList.toggle("hidden", !q.pdfWarning);

    const isStarred = state.starredIds.includes(q.id);
    const starBtn = document.getElementById("starBtn");
    starBtn.textContent = isStarred ? "★" : "☆";

    document.getElementById("qText").innerHTML = q.question;

    const imgWrap = document.getElementById("qImageWrap");
    const imgEl = document.getElementById("qImage");
    if (q.image) {
      imgEl.src = q.image;
      imgWrap.classList.remove("hidden");
    } else {
      imgWrap.classList.add("hidden");
    }

    // Assist display
    document.getElementById("ideaContent").innerHTML = q.idea || "";
    document.getElementById("formulaContent").innerHTML = q.formula || "";
    document.getElementById("formulaVarsContent").innerHTML = q.formulaVars || "";

    const stepCtrl = document.getElementById("stepControls");
    const ideaBox = document.getElementById("ideaBox");
    const formulaBox = document.getElementById("formulaBox");
    document.getElementById("toggleIdeaBtn").classList.remove("active");
    document.getElementById("toggleFormulaBtn").classList.remove("active");

    if (state.assistMode === "scaffold") {
      stepCtrl.classList.add("hidden");
      ideaBox.classList.remove("hidden");
      formulaBox.classList.remove("hidden");
    } else if (state.assistMode === "step") {
      stepCtrl.classList.remove("hidden");
      ideaBox.classList.add("hidden");
      formulaBox.classList.add("hidden");
    } else {
      stepCtrl.classList.add("hidden");
      ideaBox.classList.add("hidden");
      formulaBox.classList.add("hidden");
    }

    // Options
    const shuffleOpt = document.getElementById("shuffleOptChk").checked;
    let map = [0, 1, 2, 3];
    if (shuffleOpt) map.sort(() => Math.random() - 0.5);
    currentShuffledOpts = { map, ansIdx: map.indexOf(q.answerIndex) };

    const optList = document.getElementById("optionsList");
    optList.innerHTML = "";
    const letters = ["A", "B", "C", "D"];
    map.forEach((origIdx, dispIdx) => {
      const btn = document.createElement("button");
      btn.className = "opt-btn";
      btn.innerHTML = `<span class="opt-key">${letters[dispIdx]}</span><span>${q.options[origIdx]}</span>`;
      btn.addEventListener("click", () => selectOption(dispIdx));
      optList.appendChild(btn);
    });

    document.getElementById("feedbackBox").classList.add("hidden");
  }

  document.getElementById("toggleIdeaBtn").addEventListener("click", () => {
    stepOpened.idea = !stepOpened.idea;
    document.getElementById("ideaBox").classList.toggle("hidden", !stepOpened.idea);
    document.getElementById("toggleIdeaBtn").classList.toggle("active", stepOpened.idea);
  });

  document.getElementById("toggleFormulaBtn").addEventListener("click", () => {
    stepOpened.formula = !stepOpened.formula;
    document.getElementById("formulaBox").classList.toggle("hidden", !stepOpened.formula);
    document.getElementById("toggleFormulaBtn").classList.toggle("active", stepOpened.formula);
  });

  function selectOption(dispIdx) {
    if (answeredCurrent) return;
    answeredCurrent = true;
    const q = filteredList[currentIdx];
    const isCorrect = dispIdx === currentShuffledOpts.ansIdx;
    const usedHelp =
      state.assistMode === "scaffold" ||
      (state.assistMode === "step" && (stepOpened.idea || stepOpened.formula));

    const btns = document.querySelectorAll("#optionsList .opt-btn");
    btns.forEach((b, i) => {
      b.disabled = true;
      if (i === currentShuffledOpts.ansIdx) b.classList.add("correct");
      else if (i === dispIdx && !isCorrect) b.classList.add("wrong");
    });

    // Update honest progress
    const prev = state.records[q.id] || { attempts: 0 };
    if (isCorrect) {
      if (usedHelp) {
        if (prev.status !== "solo_ok") {
          state.records[q.id] = { status: "assisted_ok", attempts: prev.attempts + 1 };
        }
        if (!state.retryIds.includes(q.id)) state.retryIds.push(q.id);
      } else {
        state.records[q.id] = { status: "solo_ok", attempts: prev.attempts + 1 };
        state.retryIds = state.retryIds.filter(id => id !== q.id);
        state.wrongIds = state.wrongIds.filter(id => id !== q.id);
      }
    } else {
      state.records[q.id] = { status: "wrong", attempts: prev.attempts + 1 };
      if (!state.wrongIds.includes(q.id)) state.wrongIds.push(q.id);
      if (!state.retryIds.includes(q.id)) state.retryIds.push(q.id);
    }
    saveState();

    // Show feedback
    const fbBox = document.getElementById("feedbackBox");
    const fbHead = document.getElementById("feedbackHeader");
    fbBox.classList.remove("hidden");
    if (isCorrect && !usedHelp) {
      fbHead.className = "feedback-header ok";
      fbHead.textContent = "✅ Chính xác! (Tự làm đúng — không phao)";
    } else if (isCorrect && usedHelp) {
      fbHead.className = "feedback-header warn";
      fbHead.textContent = "🛟 Đúng (có trợ giúp) — Đã thêm vào nhóm 'Cần tự làm lại'";
    } else {
      fbHead.className = "feedback-header bad";
      const letters = ["A", "B", "C", "D"];
      fbHead.textContent = `❌ Sai rồi! Đáp án đúng là ${letters[currentShuffledOpts.ansIdx]}`;
    }

    const pwBox = document.getElementById("pdfWarningBox");
    if (q.pdfWarning) {
      pwBox.textContent = "⚠️ Cảnh báo PDF: " + q.pdfWarning;
      pwBox.classList.remove("hidden");
    } else {
      pwBox.classList.add("hidden");
    }

    document.getElementById("fbTip").innerHTML = q.quickTip || "—";
    document.getElementById("fbSolution").innerHTML = q.solution || "";
    const trapUl = document.getElementById("fbTraps");
    trapUl.innerHTML = "";
    const letters = ["A", "B", "C", "D"];
    currentShuffledOpts.map.forEach((origIdx, dispI) => {
      const li = document.createElement("li");
      li.innerHTML = `<strong>${letters[dispI]}:</strong> ${(q.trapNotes && q.trapNotes[origIdx]) || ""}`;
      trapUl.appendChild(li);
    });
  }

  document.getElementById("starBtn").addEventListener("click", () => {
    if (!filteredList.length) return;
    const id = filteredList[currentIdx].id;
    if (state.starredIds.includes(id)) {
      state.starredIds = state.starredIds.filter(x => x !== id);
    } else {
      state.starredIds.push(id);
    }
    saveState();
    document.getElementById("starBtn").textContent = state.starredIds.includes(id) ? "★" : "☆";
  });

  document.getElementById("prevBtn").addEventListener("click", () => {
    if (currentIdx > 0) { currentIdx--; renderQuestion(); }
  });
  document.getElementById("nextBtn").addEventListener("click", () => {
    if (currentIdx < filteredList.length - 1) { currentIdx++; renderQuestion(); }
  });
  document.getElementById("jumpBtn").addEventListener("click", () => {
    const val = parseInt(document.getElementById("jumpInput").value, 10);
    if (val >= 1 && val <= filteredList.length) {
      currentIdx = val - 1;
      renderQuestion();
    }
  });

  // Image modal
  document.getElementById("qImage").addEventListener("click", e => {
    document.getElementById("imgModalSrc").src = e.target.src;
    document.getElementById("imgModal").classList.remove("hidden");
  });
  document.getElementById("imgModalClose").addEventListener("click", () => {
    document.getElementById("imgModal").classList.add("hidden");
  });
  document.getElementById("imgModal").addEventListener("click", e => {
    if (e.target.id === "imgModal") document.getElementById("imgModal").classList.add("hidden");
  });

  // EXAM MODE
  document.getElementById("startExamBtn").addEventListener("click", () => {
    if (!allQuestions.length) return alert("Chưa có dữ liệu câu hỏi.");
    const count = Math.min(allQuestions.length, Math.max(1, parseInt(document.getElementById("examCount").value, 10) || 40));
    const mins = Math.max(1, parseInt(document.getElementById("examMinutes").value, 10) || 60);

    // Balanced sampling across chapters
    const byCh = {};
    allQuestions.forEach(q => {
      byCh[q.chapter] = byCh[q.chapter] || [];
      byCh[q.chapter].push(q);
    });
    const chKeys = Object.keys(byCh);
    chKeys.forEach(k => byCh[k].sort(() => Math.random() - 0.5));
    const picked = [];
    let idx = 0;
    while (picked.length < count) {
      let added = false;
      for (const k of chKeys) {
        if (byCh[k][idx] && picked.length < count) {
          picked.push(byCh[k][idx]);
          added = true;
        }
      }
      if (!added) break;
      idx++;
    }

    examState = { active: true, items: picked, answers: {}, secLeft: mins * 60, timerId: null };
    document.getElementById("examSetup").classList.add("hidden");
    document.getElementById("examResult").classList.add("hidden");
    document.getElementById("examRunner").classList.remove("hidden");
    renderExam();
    startExamTimer();
  });

  function renderExam() {
    const listEl = document.getElementById("examQuestionsList");
    listEl.innerHTML = "";
    const letters = ["A", "B", "C", "D"];
    examState.items.forEach((q, idx) => {
      const card = document.createElement("div");
      card.className = "card";
      card.innerHTML = `<div class="q-meta"><span class="q-counter">Câu ${idx + 1}/${examState.items.length}</span><span class="tag">${q.chapter}</span></div>
        <div class="q-text">${q.question}</div>
        ${q.image ? `<div class="q-img-wrap"><img src="${q.image}" alt="" /></div>` : ""}
        <div class="options-list" id="ex_opts_${idx}"></div>`;
      listEl.appendChild(card);
      const optsWrap = card.querySelector(`#ex_opts_${idx}`);
      q.options.forEach((opt, oi) => {
        const btn = document.createElement("button");
        btn.className = "opt-btn";
        btn.innerHTML = `<span class="opt-key">${letters[oi]}</span><span>${opt}</span>`;
        btn.addEventListener("click", () => {
          examState.answers[idx] = oi;
          optsWrap.querySelectorAll(".opt-btn").forEach((b, bi) => b.classList.toggle("selected", bi === oi));
          document.getElementById("examProgress").textContent = `Đã làm: ${Object.keys(examState.answers).length}/${examState.items.length}`;
        });
        optsWrap.appendChild(btn);
      });
    });
    document.getElementById("examProgress").textContent = `Đã làm: 0/${examState.items.length}`;
  }

  function startExamTimer() {
    clearInterval(examState.timerId);
    const updateTxt = () => {
      const m = Math.floor(examState.secLeft / 60);
      const s = examState.secLeft % 60;
      document.getElementById("examTimer").textContent = `${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`;
    };
    updateTxt();
    examState.timerId = setInterval(() => {
      examState.secLeft--;
      updateTxt();
      if (examState.secLeft <= 0) submitExam();
    }, 1000);
  }

  document.getElementById("submitExamBtn").addEventListener("click", submitExam);

  function submitExam() {
    clearInterval(examState.timerId);
    examState.active = false;
    let score = 0;
    const letters = ["A", "B", "C", "D"];
    let reviewHtml = "";
    examState.items.forEach((q, idx) => {
      const chosen = examState.answers[idx];
      const ok = chosen === q.answerIndex;
      if (ok) {
        score++;
        state.records[q.id] = { status: "solo_ok", attempts: ((state.records[q.id] && state.records[q.id].attempts) || 0) + 1 };
        state.retryIds = state.retryIds.filter(id => id !== q.id);
        state.wrongIds = state.wrongIds.filter(id => id !== q.id);
      } else {
        state.records[q.id] = { status: "wrong", attempts: ((state.records[q.id] && state.records[q.id].attempts) || 0) + 1 };
        if (!state.wrongIds.includes(q.id)) state.wrongIds.push(q.id);
      }
      reviewHtml += `<div class="card">
        <div class="q-meta"><span class="q-counter">Câu ${idx + 1} (${q.id})</span>
        <span class="tag ${ok ? "tag-rep" : "tag-warn"}">${ok ? "✅ Đúng" : "❌ Sai (Chọn: " + (chosen !== undefined ? letters[chosen] : "Bỏ trống") + " | Đúng: " + letters[q.answerIndex] + ")"}</span></div>
        <div class="q-text">${q.question}</div>
        <div class="fb-block"><strong>Công thức:</strong> ${q.formula}</div>
        <div class="fb-block"><strong>Lời giải:</strong> ${q.solution}</div>
      </div>`;
    });
    saveState();
    const pct = Math.round((score / examState.items.length) * 100);
    document.getElementById("examRunner").classList.add("hidden");
    const resEl = document.getElementById("examResult");
    resEl.classList.remove("hidden");
    resEl.innerHTML = `<h2>Kết quả: ${score}/${examState.items.length} (${pct}%)</h2>
      <button id="newExamBtn" class="btn-primary" style="margin-bottom:12px;">Làm đề khác</button>
      ${reviewHtml}`;
    document.getElementById("newExamBtn").addEventListener("click", () => {
      resEl.classList.add("hidden");
      document.getElementById("examSetup").classList.remove("hidden");
    });
  }

  // FLASHCARDS
  ["fcChapterFilter", "fcStatusFilter"].forEach(id => {
    document.getElementById(id).addEventListener("change", () => {
      fcIdx = 0;
      renderFlashcard();
    });
  });

  function renderFlashcard() {
    const ch = document.getElementById("fcChapterFilter").value;
    const st = document.getElementById("fcStatusFilter").value;
    fcFiltered = allFlashcards.filter(c => {
      if (ch !== "all" && c.chapter !== ch) return false;
      const curSt = state.fcStatus[c.id] || "review";
      if (st !== "all" && curSt !== st) return false;
      return true;
    });
    const emptyEl = document.getElementById("fcEmpty");
    const stageEl = document.getElementById("fcStage");
    if (!fcFiltered.length) {
      emptyEl.classList.remove("hidden");
      stageEl.classList.add("hidden");
      return;
    }
    emptyEl.classList.add("hidden");
    stageEl.classList.remove("hidden");
    if (fcIdx >= fcFiltered.length) fcIdx = 0;
    const c = fcFiltered[fcIdx];
    fcFlipped = false;
    document.querySelector(".fc-front").classList.remove("hidden");
    document.querySelector(".fc-back").classList.add("hidden");
    document.getElementById("fcChapterTag").textContent = c.chapter;
    document.getElementById("fcFrontTitle").innerHTML = c.front;
    document.getElementById("fcFormula").innerHTML = c.formula;
    document.getElementById("fcUnits").innerHTML = c.units;
    document.getElementById("fcConfuse").innerHTML = c.confuse;
    document.getElementById("fcTip").innerHTML = c.tip;
    document.getElementById("fcCounter").textContent = `Thẻ ${fcIdx + 1} / ${fcFiltered.length} (${state.fcStatus[c.id] === "known" ? "Đã thuộc" : "Cần ôn"})`;
  }

  function flipFlashcard() {
    if (!fcFiltered.length) return;
    fcFlipped = !fcFlipped;
    document.querySelector(".fc-front").classList.toggle("hidden", fcFlipped);
    document.querySelector(".fc-back").classList.toggle("hidden", !fcFlipped);
  }
  document.getElementById("fcCard").addEventListener("click", flipFlashcard);
  document.getElementById("fcPrevBtn").addEventListener("click", () => { if (fcIdx > 0) { fcIdx--; renderFlashcard(); } });
  document.getElementById("fcNextBtn").addEventListener("click", () => { if (fcIdx < fcFiltered.length - 1) { fcIdx++; renderFlashcard(); } });
  document.getElementById("fcKnownBtn").addEventListener("click", () => {
    if (!fcFiltered.length) return;
    state.fcStatus[fcFiltered[fcIdx].id] = "known";
    saveState();
    if (fcIdx < fcFiltered.length - 1) fcIdx++;
    renderFlashcard();
  });
  document.getElementById("fcReviewBtn").addEventListener("click", () => {
    if (!fcFiltered.length) return;
    state.fcStatus[fcFiltered[fcIdx].id] = "review";
    saveState();
    if (fcIdx < fcFiltered.length - 1) fcIdx++;
    renderFlashcard();
  });

  // STATS
  function renderStats() {
    const solo = Object.values(state.records).filter(r => r.status === "solo_ok").length;
    const assisted = Object.values(state.records).filter(r => r.status === "assisted_ok").length;
    const wrong = Object.values(state.records).filter(r => r.status === "wrong").length;
    document.getElementById("statsSummary").innerHTML = `
      <div class="stat-box"><div class="stat-val">${allQuestions.length}</div><div>Tổng câu đã nạp</div></div>
      <div class="stat-box"><div class="stat-val" style="color:var(--ok)">${solo}</div><div>Tự làm đúng</div></div>
      <div class="stat-box"><div class="stat-val" style="color:var(--warn)">${assisted}</div><div>Đúng (có phao)</div></div>
      <div class="stat-box"><div class="stat-val" style="color:var(--danger)">${wrong}</div><div>Đang sai</div></div>
      <div class="stat-box"><div class="stat-val">${state.retryIds.length}</div><div>Cần tự làm lại</div></div>
    `;

    const chMap = {};
    allQuestions.forEach(q => {
      chMap[q.chapter] = chMap[q.chapter] || { total: 0, solo: 0, assisted: 0, wrong: 0 };
      chMap[q.chapter].total++;
      const rec = state.records[q.id];
      if (rec) {
        if (rec.status === "solo_ok") chMap[q.chapter].solo++;
        else if (rec.status === "assisted_ok") chMap[q.chapter].assisted++;
        else if (rec.status === "wrong") chMap[q.chapter].wrong++;
      }
    });
    const tbody = document.getElementById("statsChapterBody");
    tbody.innerHTML = "";
    Object.entries(chMap).forEach(([ch, d]) => {
      const pct = d.total ? Math.round((d.solo / d.total) * 100) : 0;
      const tr = document.createElement("tr");
      tr.innerHTML = `<td>${ch}</td><td>${d.total}</td><td>${d.solo}</td><td>${d.assisted}</td><td>${d.wrong}</td><td><strong>${pct}%</strong></td>`;
      tbody.appendChild(tr);
    });
  }

  document.getElementById("resetProgressBtn").addEventListener("click", () => {
    if (confirm("Xóa toàn bộ tiến độ làm bài, kho câu sai và trạng thái flashcard?")) {
      state = { ...structuredClone(defaultState), dark: state.dark };
      saveState();
      renderStats();
      applyFilters(true);
    }
  });

  // Keyboard shortcuts
  document.addEventListener("keydown", e => {
    if (e.target.tagName === "INPUT" || e.target.tagName === "SELECT" || e.target.tagName === "TEXTAREA") return;
    const activeTab = document.querySelector(".tab-btn.active").dataset.tab;
    if (activeTab === "practice") {
      const k = e.key.toLowerCase();
      if (["1", "a"].includes(k)) selectOption(0);
      else if (["2", "b"].includes(k)) selectOption(1);
      else if (["3", "c"].includes(k)) selectOption(2);
      else if (["4", "d"].includes(k)) selectOption(3);
      else if (e.key === "Enter") {
        e.preventDefault();
        if (currentIdx < filteredList.length - 1) { currentIdx++; renderQuestion(); }
      } else if (k === "s") {
        document.getElementById("starBtn").click();
      }
    } else if (activeTab === "flashcards") {
      if (e.code === "Space" || e.key.toLowerCase() === "f") {
        e.preventDefault();
        flipFlashcard();
      }
    }
  });

  // Boot
  applyTheme();
  initFilters();
  updateTopBadge();
  // Sync active assist pill
  document.querySelectorAll(".pill[data-assist]").forEach(b => {
    b.classList.toggle("active", b.dataset.assist === state.assistMode);
  });
  applyFilters(true);
})();
