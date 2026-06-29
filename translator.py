"""
NLP Translator Pro v2.0 — Beautiful Redesign
Install: pip install PyQt5 deep-translator langdetect nltk
Run:     python translator_v2.py
"""

import sys, time, nltk
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *

from deep_translator import GoogleTranslator
from langdetect import detect, DetectorFactory
DetectorFactory.seed = 0

for pkg in ("punkt", "punkt_tab"):
    try:
        nltk.data.find(f"tokenizers/{pkg}")
    except LookupError:
        nltk.download(pkg, quiet=True)

# ── Languages ─────────────────────────────────────────────
LANGUAGES = {
    "Auto Detect": "auto", "Afrikaans": "af", "Albanian": "sq",
    "Arabic": "ar", "Bengali": "bn", "Bulgarian": "bg",
    "Chinese (Simplified)": "zh-CN", "Chinese (Traditional)": "zh-TW",
    "Croatian": "hr", "Czech": "cs", "Danish": "da", "Dutch": "nl",
    "English": "en", "Finnish": "fi", "French": "fr", "German": "de",
    "Greek": "el", "Gujarati": "gu", "Hebrew": "he", "Hindi": "hi",
    "Hungarian": "hu", "Indonesian": "id", "Italian": "it",
    "Japanese": "ja", "Kannada": "kn", "Korean": "ko", "Malay": "ms",
    "Malayalam": "ml", "Marathi": "mr", "Nepali": "ne", "Norwegian": "no",
    "Persian": "fa", "Polish": "pl", "Portuguese": "pt", "Punjabi": "pa",
    "Romanian": "ro", "Russian": "ru", "Serbian": "sr", "Slovak": "sk",
    "Spanish": "es", "Swahili": "sw", "Swedish": "sv", "Tagalog": "tl",
    "Tamil": "ta", "Telugu": "te", "Thai": "th", "Turkish": "tr",
    "Ukrainian": "uk", "Urdu": "ur", "Vietnamese": "vi", "Welsh": "cy",
}
CODE_TO_NAME = {v: k for k, v in LANGUAGES.items()}

# ── Palette ───────────────────────────────────────────────
BG       = "#F7F8FC"
SURFACE  = "#FFFFFF"
BORDER   = "#E2E8F0"
ACCENT   = "#6C63FF"
ACCENT_D = "#5A52D5"
ACCENT_L = "#EEF0FF"
TEXT_PRI = "#1A1D2E"
TEXT_SEC = "#64748B"
TEXT_DIM = "#94A3B8"
SUCCESS  = "#10B981"
ERROR    = "#EF4444"
GRAD_A   = "#6C63FF"
GRAD_B   = "#A78BFA"

QSS = f"""
* {{ font-family: 'Segoe UI', 'Inter', sans-serif; }}

QMainWindow, #root {{
    background: {BG};
}}

/* ── Header ── */
#header {{
    background: qlineargradient(x1:0,y1:0,x2:1,y2:1,
        stop:0 {GRAD_A}, stop:1 {GRAD_B});
    border-radius: 0px;
}}

/* ── Cards ── */
#card {{
    background: {SURFACE};
    border: 1.5px solid {BORDER};
    border-radius: 16px;
}}

/* ── Text areas ── */
QTextEdit {{
    background: {SURFACE};
    color: {TEXT_PRI};
    border: none;
    border-radius: 0px;
    padding: 16px;
    font-size: 15px;
    line-height: 1.7;
    selection-background-color: {ACCENT_L};
    selection-color: {ACCENT};
}}
QTextEdit:focus {{ background: #FAFBFF; }}

/* ── Combos ── */
QComboBox {{
    background: {SURFACE};
    color: {TEXT_PRI};
    border: 1.5px solid {BORDER};
    border-radius: 10px;
    padding: 9px 14px;
    font-size: 13px;
    font-weight: 500;
    min-width: 190px;
}}
QComboBox:hover {{ border-color: {ACCENT}; background: {ACCENT_L}; }}
QComboBox:focus {{ border-color: {ACCENT}; }}
QComboBox::drop-down {{ border: none; width: 30px; }}
QComboBox::down-arrow {{
    border-left: 5px solid transparent;
    border-right: 5px solid transparent;
    border-top: 5px solid {TEXT_SEC};
    margin-right: 10px;
}}
QComboBox QAbstractItemView {{
    background: {SURFACE};
    color: {TEXT_PRI};
    border: 1.5px solid {BORDER};
    border-radius: 10px;
    selection-background-color: {ACCENT_L};
    selection-color: {ACCENT};
    outline: none;
    padding: 4px;
}}

/* ── Primary button ── */
QPushButton#primaryBtn {{
    background: qlineargradient(x1:0,y1:0,x2:1,y2:0,
        stop:0 {GRAD_A}, stop:1 {GRAD_B});
    color: white;
    border: none;
    border-radius: 12px;
    padding: 14px 32px;
    font-size: 15px;
    font-weight: 700;
    letter-spacing: 0.3px;
}}
QPushButton#primaryBtn:hover {{
    background: qlineargradient(x1:0,y1:0,x2:1,y2:0,
        stop:0 #7C74FF, stop:1 #B79BFF);
}}
QPushButton#primaryBtn:pressed {{
    background: {ACCENT_D};
}}
QPushButton#primaryBtn:disabled {{
    background: {BORDER};
    color: {TEXT_DIM};
}}

/* ── Swap button ── */
QPushButton#swapBtn {{
    background: {SURFACE};
    color: {ACCENT};
    border: 2px solid {ACCENT};
    border-radius: 22px;
    font-size: 16px;
    font-weight: bold;
    padding: 0px;
}}
QPushButton#swapBtn:hover {{
    background: {ACCENT};
    color: white;
}}

/* ── Ghost buttons ── */
QPushButton#ghostBtn {{
    background: transparent;
    color: {TEXT_SEC};
    border: 1.5px solid {BORDER};
    border-radius: 8px;
    padding: 6px 14px;
    font-size: 12px;
    font-weight: 500;
}}
QPushButton#ghostBtn:hover {{
    background: {ACCENT_L};
    color: {ACCENT};
    border-color: {ACCENT};
}}

/* ── Icon pill buttons ── */
QPushButton#pillBtn {{
    background: {ACCENT_L};
    color: {ACCENT};
    border: none;
    border-radius: 14px;
    padding: 5px 14px;
    font-size: 12px;
    font-weight: 600;
}}
QPushButton#pillBtn:hover {{
    background: {ACCENT};
    color: white;
}}

/* ── Progress ── */
QProgressBar {{
    background: {BORDER};
    border: none;
    border-radius: 3px;
    height: 3px;
}}
QProgressBar::chunk {{
    background: qlineargradient(x1:0,y1:0,x2:1,y2:0,
        stop:0 {GRAD_A}, stop:1 {GRAD_B});
    border-radius: 3px;
}}

/* ── Scrollbars ── */
QScrollBar:vertical {{
    background: transparent;
    width: 5px; margin: 0;
}}
QScrollBar::handle:vertical {{
    background: {BORDER};
    border-radius: 3px;
    min-height: 30px;
}}
QScrollBar::handle:vertical:hover {{ background: {ACCENT}; }}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{ height: 0; }}

/* ── Status bar ── */
QStatusBar {{
    background: {SURFACE};
    color: {TEXT_SEC};
    font-size: 12px;
    border-top: 1px solid {BORDER};
    padding: 3px 10px;
}}

/* ── Labels ── */
QLabel#appTitle {{
    font-size: 20px;
    font-weight: 800;
    color: white;
    letter-spacing: -0.3px;
}}
QLabel#appSub {{
    font-size: 12px;
    color: rgba(255,255,255,0.75);
}}
QLabel#sectionLbl {{
    font-size: 11px;
    font-weight: 700;
    color: {TEXT_SEC};
    letter-spacing: 1.2px;
}}
QLabel#detectedLbl {{
    font-size: 12px;
    color: {ACCENT};
    font-weight: 600;
}}
QLabel#countLbl {{
    font-size: 11px;
    color: {TEXT_DIM};
}}
QLabel#speedLbl {{
    font-size: 11px;
    color: {SUCCESS};
    font-weight: 600;
}}
QLabel#divider {{
    background: {BORDER};
    max-height: 1px;
    min-height: 1px;
}}
"""

# ── Worker Thread ─────────────────────────────────────────
class Worker(QThread):
    done     = pyqtSignal(str, float)
    err      = pyqtSignal(str)
    detected = pyqtSignal(str)

    def __init__(self, text, src, tgt):
        super().__init__()
        self.text, self.src, self.tgt = text, src, tgt

    def run(self):
        try:
            t0  = time.perf_counter()
            src = self.src
            if src == "auto":
                code = detect(self.text)
                src  = code
                self.detected.emit(CODE_TO_NAME.get(code, code.upper()))

            try:
                sents = nltk.sent_tokenize(self.text)
            except Exception:
                sents = [self.text]

            chunks, buf = [], ""
            for s in sents:
                if len(buf) + len(s) < 4500:
                    buf = (buf + " " + s).strip()
                else:
                    if buf: chunks.append(buf)
                    buf = s
            if buf: chunks.append(buf)

            parts = [GoogleTranslator(source=src, target=self.tgt).translate(c) for c in chunks]
            self.done.emit(" ".join(parts), (time.perf_counter() - t0) * 1000)
        except Exception as e:
            self.err.emit(str(e))


# ── Animated Translate Button ─────────────────────────────
class TranslateButton(QPushButton):
    def __init__(self, parent=None):
        super().__init__("Translate", parent)
        self.setObjectName("primaryBtn")
        self.setFixedHeight(50)
        self._dots = 0
        self._timer = QTimer(self)
        self._timer.timeout.connect(self._tick)

    def start_loading(self):
        self._dots = 0
        self._timer.start(400)
        self.setEnabled(False)

    def stop_loading(self):
        self._timer.stop()
        self.setText("Translate")
        self.setEnabled(True)

    def _tick(self):
        self._dots = (self._dots + 1) % 4
        self.setText("Translating" + "." * self._dots)


# ══════════════════════════════════════════════════════════
#  MAIN WINDOW
# ══════════════════════════════════════════════════════════
class App(QMainWindow):
    def __init__(self):
        super().__init__()
        self.worker  = None
        self.history = []
        self.setWindowTitle("LinguaAI — Translator")
        self.setMinimumSize(980, 700)
        self.resize(1140, 760)
        self.setStyleSheet(QSS)

        sc = QApplication.primaryScreen().geometry()
        self.move((sc.width()-1140)//2, (sc.height()-760)//2)

        self._build()
        self._connect()
        self.statusBar().showMessage("Ready  •  60+ languages  •  NLP powered")

    def _build(self):
        root = QWidget()
        root.setObjectName("root")
        self.setCentralWidget(root)
        main = QVBoxLayout(root)
        main.setContentsMargins(0, 0, 0, 0)
        main.setSpacing(0)

        # ── Header ──
        main.addWidget(self._header())

        # ── Progress bar ──
        self.prog = QProgressBar()
        self.prog.setRange(0, 0)
        self.prog.setFixedHeight(3)
        self.prog.hide()
        main.addWidget(self.prog)

        # ── Body ──
        body = QWidget()
        body.setObjectName("root")
        body_l = QVBoxLayout(body)
        body_l.setContentsMargins(24, 20, 24, 16)
        body_l.setSpacing(16)

        # Lang selector row
        body_l.addLayout(self._lang_row())

        # Main panels
        panels = QHBoxLayout()
        panels.setSpacing(16)
        panels.addWidget(self._src_card(), 1)
        panels.addWidget(self._btn_col())
        panels.addWidget(self._tgt_card(), 1)
        body_l.addLayout(panels, 1)

        # Bottom: quick langs + history
        body_l.addLayout(self._bottom())

        main.addWidget(body, 1)

    # ── Header ────────────────────────────────────────────
    def _header(self):
        w = QWidget()
        w.setObjectName("header")
        w.setFixedHeight(72)
        h = QHBoxLayout(w)
        h.setContentsMargins(28, 0, 28, 0)

        # Globe emoji + title
        globe = QLabel("🌐")
        globe.setStyleSheet("font-size: 28px;")

        col = QVBoxLayout()
        col.setSpacing(1)
        t = QLabel("LinguaAI Translator")
        t.setObjectName("appTitle")
        s = QLabel("Natural Language Processing  •  60+ Languages  •  Instant Detection")
        s.setObjectName("appSub")
        col.addWidget(t)
        col.addWidget(s)

        # Stats badge
        self.badge = QLabel("NLP Ready ✓")
        self.badge.setStyleSheet(
            "background: rgba(255,255,255,0.2); color: white; "
            "border-radius: 12px; padding: 4px 14px; font-size: 12px; font-weight: 600;"
        )

        h.addWidget(globe)
        h.addSpacing(10)
        h.addLayout(col)
        h.addStretch()
        h.addWidget(self.badge)
        return w

    # ── Lang row ──────────────────────────────────────────
    def _lang_row(self):
        h = QHBoxLayout()
        h.setSpacing(12)

        # Source side
        src_box = QHBoxLayout()
        src_lbl = QLabel("FROM")
        src_lbl.setObjectName("sectionLbl")
        self.src_combo = QComboBox()
        self.src_combo.addItems(list(LANGUAGES.keys()))
        self.src_combo.setCurrentText("Auto Detect")
        self.src_combo.setMaxVisibleItems(18)
        self.det_lbl = QLabel("")
        self.det_lbl.setObjectName("detectedLbl")
        src_box.addWidget(src_lbl)
        src_box.addSpacing(8)
        src_box.addWidget(self.src_combo)
        src_box.addSpacing(8)
        src_box.addWidget(self.det_lbl)

        # Swap
        self.swap_btn = QPushButton("⇄")
        self.swap_btn.setObjectName("swapBtn")
        self.swap_btn.setFixedSize(44, 44)
        self.swap_btn.setToolTip("Swap languages")

        # Target side
        tgt_box = QHBoxLayout()
        tgt_lbl = QLabel("TO")
        tgt_lbl.setObjectName("sectionLbl")
        self.tgt_combo = QComboBox()
        self.tgt_combo.addItems([k for k in LANGUAGES if k != "Auto Detect"])
        self.tgt_combo.setCurrentText("Hindi")
        self.tgt_combo.setMaxVisibleItems(18)
        tgt_box.addWidget(tgt_lbl)
        tgt_box.addSpacing(8)
        tgt_box.addWidget(self.tgt_combo)

        h.addLayout(src_box)
        h.addStretch()
        h.addWidget(self.swap_btn)
        h.addStretch()
        h.addLayout(tgt_box)
        return h

    # ── Source card ───────────────────────────────────────
    def _src_card(self):
        card = QFrame()
        card.setObjectName("card")
        v = QVBoxLayout(card)
        v.setContentsMargins(0, 0, 0, 0)
        v.setSpacing(0)

        # Card header
        ch = QWidget()
        ch.setStyleSheet(f"background: {ACCENT_L}; border-radius: 14px 14px 0 0;")
        ch.setFixedHeight(42)
        chl = QHBoxLayout(ch)
        chl.setContentsMargins(16, 0, 12, 0)
        lbl = QLabel("✏  Source Text")
        lbl.setStyleSheet(f"color: {ACCENT}; font-size: 12px; font-weight: 700; background: transparent;")
        self.char_lbl = QLabel("0 chars")
        self.char_lbl.setObjectName("countLbl")
        self.char_lbl.setStyleSheet(f"background: transparent; color: {TEXT_DIM}; font-size: 11px;")
        chl.addWidget(lbl)
        chl.addStretch()
        chl.addWidget(self.char_lbl)

        # Text area
        self.src_txt = QTextEdit()
        self.src_txt.setPlaceholderText(
            "Type or paste your text here…\n\n"
            "  Auto-detects language instantly\n"
            "  Handles long texts with smart chunking\n"
            "  Press Ctrl+Enter to translate"
        )
        self.src_txt.setMinimumHeight(280)

        # Divider
        div = QLabel()
        div.setObjectName("divider")

        # Footer
        ft = QWidget()
        ft.setFixedHeight(44)
        ftl = QHBoxLayout(ft)
        ftl.setContentsMargins(16, 0, 12, 0)
        self.word_lbl = QLabel("0 words")
        self.word_lbl.setObjectName("countLbl")
        self.clear_btn = QPushButton("✕  Clear")
        self.clear_btn.setObjectName("ghostBtn")
        self.clear_btn.setFixedHeight(30)
        ftl.addWidget(self.word_lbl)
        ftl.addStretch()
        ftl.addWidget(self.clear_btn)

        v.addWidget(ch)
        v.addWidget(self.src_txt, 1)
        v.addWidget(div)
        v.addWidget(ft)
        return card

    # ── Centre column ─────────────────────────────────────
    def _btn_col(self):
        w = QWidget()
        w.setFixedWidth(120)
        v = QVBoxLayout(w)
        v.setAlignment(Qt.AlignCenter)
        v.setSpacing(10)

        self.tr_btn = TranslateButton()
        self.tr_btn.setMinimumWidth(110)
        v.addWidget(self.tr_btn)

        hint = QLabel("Ctrl+Enter")
        hint.setAlignment(Qt.AlignCenter)
        hint.setStyleSheet(f"color: {TEXT_DIM}; font-size: 10px;")
        v.addWidget(hint)
        return w

    # ── Target card ───────────────────────────────────────
    def _tgt_card(self):
        card = QFrame()
        card.setObjectName("card")
        v = QVBoxLayout(card)
        v.setContentsMargins(0, 0, 0, 0)
        v.setSpacing(0)

        ch = QWidget()
        ch.setStyleSheet(f"background: #F0FDF4; border-radius: 14px 14px 0 0;")
        ch.setFixedHeight(42)
        chl = QHBoxLayout(ch)
        chl.setContentsMargins(16, 0, 12, 0)
        lbl = QLabel("✓  Translation")
        lbl.setStyleSheet(f"color: {SUCCESS}; font-size: 12px; font-weight: 700; background: transparent;")
        self.speed_lbl = QLabel("")
        self.speed_lbl.setObjectName("speedLbl")
        self.speed_lbl.setStyleSheet(f"background: transparent; color: {SUCCESS}; font-size: 11px; font-weight: 600;")
        chl.addWidget(lbl)
        chl.addStretch()
        chl.addWidget(self.speed_lbl)

        self.tgt_txt = QTextEdit()
        self.tgt_txt.setPlaceholderText("Your translation will appear here…")
        self.tgt_txt.setReadOnly(True)
        self.tgt_txt.setMinimumHeight(280)

        div = QLabel()
        div.setObjectName("divider")

        ft = QWidget()
        ft.setFixedHeight(44)
        ftl = QHBoxLayout(ft)
        ftl.setContentsMargins(16, 0, 12, 0)
        self.out_lbl = QLabel("")
        self.out_lbl.setObjectName("countLbl")
        self.copy_btn = QPushButton("⧉  Copy")
        self.copy_btn.setObjectName("ghostBtn")
        self.copy_btn.setFixedHeight(30)
        ftl.addWidget(self.out_lbl)
        ftl.addStretch()
        ftl.addWidget(self.copy_btn)

        v.addWidget(ch)
        v.addWidget(self.tgt_txt, 1)
        v.addWidget(div)
        v.addWidget(ft)
        return card

    # ── Bottom bar ────────────────────────────────────────
    def _bottom(self):
        h = QHBoxLayout()
        h.setSpacing(8)

        ql = QLabel("Quick:")
        ql.setObjectName("sectionLbl")
        h.addWidget(ql)
        h.addSpacing(4)

        for lang in ["English", "Hindi", "Punjabi", "French", "Spanish", "Arabic", "Japanese", "German", "Russian", "Korean"]:
            b = QPushButton(lang)
            b.setObjectName("pillBtn")
            b.setFixedHeight(28)
            b.clicked.connect(lambda _, l=lang: self.tgt_combo.setCurrentText(l))
            h.addWidget(b)

        h.addStretch()

        # History
        self.hist_lbl = QLabel("")
        self.hist_lbl.setObjectName("countLbl")
        h.addWidget(self.hist_lbl)
        return h

    # ── Connect ───────────────────────────────────────────
    def _connect(self):
        self.tr_btn.clicked.connect(self.translate)
        self.clear_btn.clicked.connect(self._clear)
        self.copy_btn.clicked.connect(self._copy)
        self.swap_btn.clicked.connect(self._swap)
        self.src_txt.textChanged.connect(self._stats)
        QShortcut(QKeySequence("Ctrl+Return"), self, self.translate)
        QShortcut(QKeySequence("Ctrl+Enter"),  self, self.translate)

    # ── Translate ─────────────────────────────────────────
    def translate(self):
        text = self.src_txt.toPlainText().strip()
        if not text:
            self._flash_status("⚠  Please enter some text first.", ERROR)
            return
        src = LANGUAGES[self.src_combo.currentText()]
        tgt = LANGUAGES[self.tgt_combo.currentText()]
        if src != "auto" and src == tgt:
            self._flash_status("⚠  Source and target are the same language.", ERROR)
            return

        self.tr_btn.start_loading()
        self.prog.show()
        self.det_lbl.setText("")
        self.speed_lbl.setText("")
        self.badge.setText("Translating…")
        self.statusBar().showMessage("⏳  Translating…")

        self.worker = Worker(text, src, tgt)
        self.worker.done.connect(self._done)
        self.worker.err.connect(self._error)
        self.worker.detected.connect(lambda n: self.det_lbl.setText(f"🔍 {n}"))
        self.worker.start()

    def _done(self, result, ms):
        self.tgt_txt.setPlainText(result)
        self.speed_lbl.setText(f"⚡ {ms:.0f} ms")
        self.out_lbl.setText(f"{len(result):,} chars")
        self.badge.setText("NLP Ready ✓")
        self.statusBar().showMessage(f"✓  Translated in {ms:.0f} ms  •  {len(result):,} characters")
        self._add_history(self.src_combo.currentText(), self.tgt_combo.currentText())
        self.tr_btn.stop_loading()
        self.prog.hide()

    def _error(self, msg):
        self.badge.setText("Error ✗")
        self.statusBar().showMessage(f"✗  {msg}")
        self.tr_btn.stop_loading()
        self.prog.hide()

    def _clear(self):
        self.src_txt.clear()
        self.tgt_txt.clear()
        self.char_lbl.setText("0 chars")
        self.word_lbl.setText("0 words")
        self.speed_lbl.setText("")
        self.out_lbl.setText("")
        self.det_lbl.setText("")
        self.statusBar().showMessage("Cleared.")

    def _copy(self):
        txt = self.tgt_txt.toPlainText()
        if txt:
            QApplication.clipboard().setText(txt)
            self.copy_btn.setText("✓  Copied!")
            QTimer.singleShot(1800, lambda: self.copy_btn.setText("⧉  Copy"))

    def _swap(self):
        src = self.src_combo.currentText()
        tgt = self.tgt_combo.currentText()
        if src == "Auto Detect":
            det = self.det_lbl.text().replace("🔍 ", "")
            if det and det in LANGUAGES:
                src = det
            else:
                self.statusBar().showMessage("⚠  Select a source language to swap.")
                return
        self.src_combo.setCurrentText(tgt)
        self.tgt_combo.setCurrentText(src)
        a = self.src_txt.toPlainText()
        b = self.tgt_txt.toPlainText()
        self.src_txt.setPlainText(b)
        self.tgt_txt.setPlainText(a)
        self.det_lbl.setText("")

    def _stats(self):
        txt = self.src_txt.toPlainText()
        words = len(txt.split()) if txt.strip() else 0
        self.char_lbl.setText(f"{len(txt):,} chars")
        self.word_lbl.setText(f"{words:,} words")

    def _add_history(self, src, tgt):
        self.history.insert(0, f"{src[:3]} → {tgt[:3]}")
        self.history = self.history[:6]
        self.hist_lbl.setText("  History: " + "  |  ".join(self.history))

    def _flash_status(self, msg, color):
        self.statusBar().showMessage(msg)

# ── Entry point ───────────────────────────────────────────
def main():
    app = QApplication(sys.argv)
    app.setApplicationName("LinguaAI Translator")
    app.setStyle("Fusion")

    p = QPalette()
    p.setColor(QPalette.Window,          QColor(BG))
    p.setColor(QPalette.WindowText,      QColor(TEXT_PRI))
    p.setColor(QPalette.Base,            QColor(SURFACE))
    p.setColor(QPalette.Text,            QColor(TEXT_PRI))
    p.setColor(QPalette.Button,          QColor(SURFACE))
    p.setColor(QPalette.ButtonText,      QColor(TEXT_PRI))
    p.setColor(QPalette.Highlight,       QColor(ACCENT))
    p.setColor(QPalette.HighlightedText, QColor("#FFFFFF"))
    app.setPalette(p)

    w = App()
    w.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()