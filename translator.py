"""
╔══════════════════════════════════════════════════════════╗
║         NLP TRANSLATOR PRO — Full Working App            ║
║   Built with PyQt5 + deep-translator + langdetect        ║
╚══════════════════════════════════════════════════════════╝

Install:
    pip install PyQt5 deep-translator langdetect nltk

Run:
    python translator.py
"""

import sys
import time
import nltk
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QTextEdit, QLabel, QComboBox, QFrame,
    QGraphicsDropShadowEffect, QProgressBar, QShortcut
)
from PyQt5.QtCore import Qt, QThread, pyqtSignal, QTimer
from PyQt5.QtGui import (
    QFont, QColor, QPalette, QKeySequence
)

# ── NLP libs ──────────────────────────────────────────────
from deep_translator import GoogleTranslator
from langdetect import detect, DetectorFactory
DetectorFactory.seed = 0

# Auto-download NLTK data on first run
for pkg in ("punkt", "punkt_tab"):
    try:
        nltk.data.find(f"tokenizers/{pkg}")
    except LookupError:
        nltk.download(pkg, quiet=True)


# ══════════════════════════════════════════════════════════
#  LANGUAGE REGISTRY
# ══════════════════════════════════════════════════════════
LANGUAGES = {
    "Auto Detect":           "auto",
    "Afrikaans":             "af",
    "Albanian":              "sq",
    "Arabic":                "ar",
    "Bengali":               "bn",
    "Bosnian":               "bs",
    "Bulgarian":             "bg",
    "Catalan":               "ca",
    "Chinese (Simplified)":  "zh-CN",
    "Chinese (Traditional)": "zh-TW",
    "Croatian":              "hr",
    "Czech":                 "cs",
    "Danish":                "da",
    "Dutch":                 "nl",
    "English":               "en",
    "Estonian":              "et",
    "Finnish":               "fi",
    "French":                "fr",
    "German":                "de",
    "Greek":                 "el",
    "Gujarati":              "gu",
    "Hausa":                 "ha",
    "Hebrew":                "he",
    "Hindi":                 "hi",
    "Hungarian":             "hu",
    "Indonesian":            "id",
    "Irish":                 "ga",
    "Italian":               "it",
    "Japanese":              "ja",
    "Kannada":               "kn",
    "Korean":                "ko",
    "Latvian":               "lv",
    "Lithuanian":            "lt",
    "Malay":                 "ms",
    "Malayalam":             "ml",
    "Marathi":               "mr",
    "Nepali":                "ne",
    "Norwegian":             "no",
    "Pashto":                "ps",
    "Persian":               "fa",
    "Polish":                "pl",
    "Portuguese":            "pt",
    "Punjabi":               "pa",
    "Romanian":              "ro",
    "Russian":               "ru",
    "Serbian":               "sr",
    "Sinhala":               "si",
    "Slovak":                "sk",
    "Slovenian":             "sl",
    "Somali":                "so",
    "Spanish":               "es",
    "Swahili":               "sw",
    "Swedish":               "sv",
    "Tagalog":               "tl",
    "Tamil":                 "ta",
    "Telugu":                "te",
    "Thai":                  "th",
    "Turkish":               "tr",
    "Ukrainian":             "uk",
    "Urdu":                  "ur",
    "Vietnamese":            "vi",
    "Welsh":                 "cy",
    "Xhosa":                 "xh",
    "Yoruba":                "yo",
    "Zulu":                  "zu",
}
LANG_CODE_TO_NAME = {v: k for k, v in LANGUAGES.items()}


# ══════════════════════════════════════════════════════════
#  COLOR PALETTE  ── Deep Space theme
# ══════════════════════════════════════════════════════════
C = {
    "bg":        "#0D0F1A",
    "surface":   "#141726",
    "surface2":  "#1B1F35",
    "border":    "#252A45",
    "accent":    "#5B6EF5",
    "accent2":   "#9B5BF5",
    "success":   "#2ECC71",
    "error":     "#E74C3C",
    "text_pri":  "#E8EAF6",
    "text_sec":  "#8892B0",
    "text_dim":  "#4A5568",
    "grad_a":    "#5B6EF5",
    "grad_b":    "#9B5BF5",
}

STYLESHEET = f"""
QMainWindow, QWidget {{
    background-color: {C['bg']};
    color: {C['text_pri']};
    font-family: 'Segoe UI', 'SF Pro Display', 'Inter', sans-serif;
}}
QTextEdit {{
    background-color: {C['surface']};
    color: {C['text_pri']};
    border: 1.5px solid {C['border']};
    border-radius: 12px;
    padding: 14px 16px;
    font-size: 14px;
    selection-background-color: {C['accent']};
}}
QTextEdit:focus {{ border: 1.5px solid {C['accent']}; }}

QComboBox {{
    background-color: {C['surface2']};
    color: {C['text_pri']};
    border: 1.5px solid {C['border']};
    border-radius: 8px;
    padding: 8px 12px;
    font-size: 13px;
    min-width: 180px;
}}
QComboBox:hover {{ border-color: {C['accent']}; }}
QComboBox::drop-down {{ border: none; width: 24px; }}
QComboBox::down-arrow {{
    border-left: 5px solid transparent;
    border-right: 5px solid transparent;
    border-top: 6px solid {C['text_sec']};
    margin-right: 8px;
}}
QComboBox QAbstractItemView {{
    background-color: {C['surface2']};
    color: {C['text_pri']};
    border: 1px solid {C['border']};
    selection-background-color: {C['accent']};
    outline: none;
}}

QPushButton#translateBtn {{
    background: qlineargradient(x1:0,y1:0,x2:1,y2:0,
        stop:0 {C['grad_a']}, stop:1 {C['grad_b']});
    color: white;
    border: none;
    border-radius: 10px;
    padding: 14px 40px;
    font-size: 15px;
    font-weight: 700;
}}
QPushButton#translateBtn:hover {{
    background: qlineargradient(x1:0,y1:0,x2:1,y2:0,
        stop:0 #6B7EFF, stop:1 #AB6BFF);
}}
QPushButton#translateBtn:pressed {{
    background: qlineargradient(x1:0,y1:0,x2:1,y2:0,
        stop:0 #3D52C4, stop:1 #7B4BC4);
}}
QPushButton#translateBtn:disabled {{
    background: {C['border']};
    color: {C['text_dim']};
}}

QPushButton#swapBtn {{
    background: {C['surface2']};
    color: {C['accent']};
    border: 1.5px solid {C['accent']};
    border-radius: 20px;
    font-size: 18px;
    font-weight: bold;
    padding: 6px 14px;
}}
QPushButton#swapBtn:hover {{ background: {C['accent']}; color: white; }}

QPushButton#clearBtn {{
    background: transparent;
    color: {C['text_dim']};
    border: 1px solid {C['border']};
    border-radius: 7px;
    padding: 5px 12px;
    font-size: 12px;
}}
QPushButton#clearBtn:hover {{ color: {C['error']}; border-color: {C['error']}; }}

QPushButton#copyBtn {{
    background: transparent;
    color: {C['text_dim']};
    border: 1px solid {C['border']};
    border-radius: 7px;
    padding: 5px 12px;
    font-size: 12px;
}}
QPushButton#copyBtn:hover {{ color: {C['success']}; border-color: {C['success']}; }}

QPushButton#chipBtn {{
    background: {C['surface2']};
    color: {C['text_sec']};
    border: 1px solid {C['border']};
    border-radius: 14px;
    padding: 4px 12px;
    font-size: 11px;
}}
QPushButton#chipBtn:hover {{ border-color: {C['accent']}; color: {C['text_pri']}; }}

QProgressBar {{
    background-color: {C['surface2']};
    border: none;
    border-radius: 3px;
    height: 4px;
}}
QProgressBar::chunk {{
    background: qlineargradient(x1:0,y1:0,x2:1,y2:0,
        stop:0 {C['grad_a']}, stop:1 {C['grad_b']});
    border-radius: 3px;
}}

QStatusBar {{
    background-color: {C['surface']};
    color: {C['text_sec']};
    font-size: 12px;
    border-top: 1px solid {C['border']};
    padding: 2px 8px;
}}

QLabel#titleLbl  {{ font-size:22px; font-weight:800; color:{C['text_pri']}; }}
QLabel#subLbl    {{ font-size:12px; color:{C['text_sec']}; }}
QLabel#secLbl    {{ font-size:11px; font-weight:600; color:{C['text_sec']}; letter-spacing:1px; }}
QLabel#detLbl    {{ font-size:12px; color:{C['accent']}; font-style:italic; }}
QLabel#statsLbl  {{ font-size:11px; color:{C['text_dim']}; }}

QScrollBar:vertical {{ background:{C['surface']}; width:6px; margin:0; }}
QScrollBar::handle:vertical {{ background:{C['border']}; border-radius:3px; min-height:30px; }}
QScrollBar::handle:vertical:hover {{ background:{C['accent']}; }}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{ height:0; }}
"""


# ══════════════════════════════════════════════════════════
#  WORKER THREAD  (translation runs off UI thread)
# ══════════════════════════════════════════════════════════
class TranslateWorker(QThread):
    finished  = pyqtSignal(str, float)   # text, ms
    failed    = pyqtSignal(str)
    detected  = pyqtSignal(str)          # language name

    def __init__(self, text, src, tgt):
        super().__init__()
        self.text = text
        self.src  = src
        self.tgt  = tgt

    def run(self):
        try:
            t0 = time.perf_counter()
            src = self.src

            # ── NLP step 1: Language detection ──
            if src == "auto":
                code = detect(self.text)
                src  = code
                name = LANG_CODE_TO_NAME.get(code, code.upper())
                self.detected.emit(name)

            # ── NLP step 2: Sentence tokenization → smart chunks ──
            try:
                sentences = nltk.sent_tokenize(self.text)
            except Exception:
                sentences = [self.text]  # fallback: whole text as one chunk

            chunks, buf = [], ""
            for s in sentences:
                if len(buf) + len(s) < 4500:
                    buf = (buf + " " + s).strip()
                else:
                    if buf:
                        chunks.append(buf)
                    buf = s
            if buf:
                chunks.append(buf)

            # ── NLP step 3: Translate each chunk ──
            parts = []
            for chunk in chunks:
                tr = GoogleTranslator(source=src, target=self.tgt)
                parts.append(tr.translate(chunk))

            result  = " ".join(parts)
            elapsed = (time.perf_counter() - t0) * 1000
            self.finished.emit(result, elapsed)

        except Exception as e:
            self.failed.emit(str(e))


# ══════════════════════════════════════════════════════════
#  MAIN WINDOW
# ══════════════════════════════════════════════════════════
class TranslatorApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.worker  = None
        self.history = []
        self._init_window()
        self._build_ui()
        self._connect()

    # ── Window ────────────────────────────────────────────
    def _init_window(self):
        self.setWindowTitle("NLP Translator Pro")
        self.setMinimumSize(960, 680)
        self.resize(1120, 740)
        self.setStyleSheet(STYLESHEET)
        sc = QApplication.primaryScreen().geometry()
        self.move((sc.width()-1120)//2, (sc.height()-740)//2)

    # ── Build UI ──────────────────────────────────────────
    def _build_ui(self):
        root_w = QWidget()
        self.setCentralWidget(root_w)
        root = QVBoxLayout(root_w)
        root.setContentsMargins(24, 18, 24, 10)
        root.setSpacing(14)

        root.addLayout(self._header())
        root.addLayout(self._lang_bar())

        # Progress bar
        self.prog = QProgressBar()
        self.prog.setRange(0, 0)
        self.prog.setFixedHeight(4)
        self.prog.hide()
        root.addWidget(self.prog)

        # Text panels
        panels = QHBoxLayout()
        panels.setSpacing(10)
        panels.addLayout(self._source_panel(), 1)
        panels.addLayout(self._center_col())
        panels.addLayout(self._target_panel(), 1)
        root.addLayout(panels, 1)

        root.addLayout(self._bottom_bar())

        sb = self.statusBar()
        sb.showMessage("Ready  •  NLP: langdetect + NLTK sentence tokenizer + deep-translator")

    # ── Header ────────────────────────────────────────────
    def _header(self):
        h = QHBoxLayout()
        dot = QLabel("◈")
        dot.setStyleSheet(f"font-size:28px; color:{C['accent']}; margin-right:4px;")
        ttl = QLabel("NLP Translator Pro")
        ttl.setObjectName("titleLbl")
        sub = QLabel("60+ languages  •  auto-detect  •  sentence-aware NLP  •  Ctrl+Enter to translate")
        sub.setObjectName("subLbl")
        h.addWidget(dot)
        h.addWidget(ttl)
        h.addSpacing(10)
        h.addWidget(sub)
        h.addStretch()
        self.hdr_stats = QLabel("")
        self.hdr_stats.setObjectName("statsLbl")
        h.addWidget(self.hdr_stats)
        return h

    # ── Language bar ──────────────────────────────────────
    def _lang_bar(self):
        h = QHBoxLayout()
        h.setSpacing(10)

        src_l = QLabel("FROM")
        src_l.setObjectName("secLbl")
        self.src_combo = QComboBox()
        self.src_combo.addItems(list(LANGUAGES.keys()))
        self.src_combo.setCurrentText("Auto Detect")
        self.src_combo.setMaxVisibleItems(18)

        self.det_lbl = QLabel("")
        self.det_lbl.setObjectName("detLbl")
        self.det_lbl.setFixedWidth(170)

        self.swap_btn = QPushButton("⇄")
        self.swap_btn.setObjectName("swapBtn")
        self.swap_btn.setFixedSize(52, 38)
        self.swap_btn.setToolTip("Swap languages & text")

        tgt_l = QLabel("TO")
        tgt_l.setObjectName("secLbl")
        self.tgt_combo = QComboBox()
        self.tgt_combo.addItems([k for k in LANGUAGES if k != "Auto Detect"])
        self.tgt_combo.setCurrentText("Hindi")
        self.tgt_combo.setMaxVisibleItems(18)

        h.addWidget(src_l)
        h.addWidget(self.src_combo)
        h.addWidget(self.det_lbl)
        h.addStretch()
        h.addWidget(self.swap_btn)
        h.addStretch()
        h.addWidget(tgt_l)
        h.addWidget(self.tgt_combo)
        return h

    # ── Source panel ──────────────────────────────────────
    def _source_panel(self):
        v = QVBoxLayout()
        v.setSpacing(6)
        lbl = QLabel("SOURCE TEXT")
        lbl.setObjectName("secLbl")
        self.src_txt = QTextEdit()
        self.src_txt.setPlaceholderText(
            "Type or paste your text here…\n\n"
            "  • Supports 60+ languages\n"
            "  • NLP auto-detects source language\n"
            "  • Smart sentence-aware chunking via NLTK\n"
            "  • Press Ctrl+Enter to translate"
        )
        self.src_txt.setMinimumHeight(300)

        foot = QHBoxLayout()
        self.char_lbl = QLabel("0 chars · 0 words")
        self.char_lbl.setObjectName("statsLbl")
        self.clear_btn = QPushButton("✕  Clear")
        self.clear_btn.setObjectName("clearBtn")
        foot.addWidget(self.char_lbl)
        foot.addStretch()
        foot.addWidget(self.clear_btn)

        v.addWidget(lbl)
        v.addWidget(self.src_txt, 1)
        v.addLayout(foot)
        return v

    # ── Centre column (translate button) ──────────────────
    def _center_col(self):
        v = QVBoxLayout()
        v.setAlignment(Qt.AlignCenter)
        v.setContentsMargins(4, 0, 4, 0)

        self.tr_btn = QPushButton("▶  Translate")
        self.tr_btn.setObjectName("translateBtn")
        self.tr_btn.setMinimumWidth(140)
        self.tr_btn.setFixedHeight(48)
        v.addWidget(self.tr_btn)
        return v

    # ── Target panel ──────────────────────────────────────
    def _target_panel(self):
        v = QVBoxLayout()
        v.setSpacing(6)
        lbl = QLabel("TRANSLATION")
        lbl.setObjectName("secLbl")
        self.tgt_txt = QTextEdit()
        self.tgt_txt.setPlaceholderText("Translation will appear here…")
        self.tgt_txt.setReadOnly(True)
        self.tgt_txt.setMinimumHeight(300)

        foot = QHBoxLayout()
        self.speed_lbl = QLabel("")
        self.speed_lbl.setObjectName("statsLbl")
        self.copy_btn = QPushButton("⧉  Copy")
        self.copy_btn.setObjectName("copyBtn")
        foot.addWidget(self.speed_lbl)
        foot.addStretch()
        foot.addWidget(self.copy_btn)

        v.addWidget(lbl)
        v.addWidget(self.tgt_txt, 1)
        v.addLayout(foot)
        return v

    # ── Bottom bar (history + quick targets) ──────────────
    def _bottom_bar(self):
        h = QHBoxLayout()
        h.setSpacing(8)

        hist_lbl = QLabel("HISTORY")
        hist_lbl.setObjectName("secLbl")
        h.addWidget(hist_lbl)
        h.addSpacing(4)

        self.hist_row = QHBoxLayout()
        self.hist_row.setSpacing(6)
        h.addLayout(self.hist_row)
        h.addStretch()

        # Quick-target shortcuts
        for lang in ["English", "Hindi", "Punjabi", "French", "Spanish", "Arabic", "Japanese", "German"]:
            b = QPushButton(lang)
            b.setObjectName("chipBtn")
            b.clicked.connect(lambda _, l=lang: self.tgt_combo.setCurrentText(l))
            h.addWidget(b)

        return h

    # ── Connect signals ───────────────────────────────────
    def _connect(self):
        self.tr_btn.clicked.connect(self.do_translate)
        self.clear_btn.clicked.connect(self._clear)
        self.copy_btn.clicked.connect(self._copy)
        self.swap_btn.clicked.connect(self._swap)
        self.src_txt.textChanged.connect(self._update_stats)
        QShortcut(QKeySequence("Ctrl+Return"), self, self.do_translate)
        QShortcut(QKeySequence("Ctrl+Enter"),  self, self.do_translate)

    # ── Translate ─────────────────────────────────────────
    def do_translate(self):
        text = self.src_txt.toPlainText().strip()
        if not text:
            self.statusBar().showMessage("⚠  Please enter text to translate.")
            return

        src_name = self.src_combo.currentText()
        tgt_name = self.tgt_combo.currentText()
        src_code = LANGUAGES[src_name]
        tgt_code = LANGUAGES[tgt_name]

        if src_code != "auto" and src_code == tgt_code:
            self.statusBar().showMessage("⚠  Source and target are the same language.")
            return

        # Set loading state
        self.tr_btn.setEnabled(False)
        self.tr_btn.setText("Translating…")
        self.prog.show()
        self.det_lbl.setText("")
        self.statusBar().showMessage("⏳  Translating…")

        self.worker = TranslateWorker(text, src_code, tgt_code)
        self.worker.finished.connect(self._on_done)
        self.worker.failed.connect(self._on_error)
        self.worker.detected.connect(lambda n: self.det_lbl.setText(f"Detected: {n}"))
        self.worker.start()

    def _on_done(self, result: str, ms: float):
        self.tgt_txt.setPlainText(result)
        self.speed_lbl.setText(f"⚡ {ms:.0f} ms")
        self.statusBar().showMessage(
            f"✓  Done in {ms:.0f} ms  •  {len(result):,} output chars"
        )
        self._add_history(
            self.src_txt.toPlainText()[:35],
            self.src_combo.currentText(),
            self.tgt_combo.currentText()
        )
        self._reset_btn()

    def _on_error(self, msg: str):
        self.statusBar().showMessage(f"✗  Error: {msg}")
        self._reset_btn()

    def _reset_btn(self):
        self.tr_btn.setEnabled(True)
        self.tr_btn.setText("▶  Translate")
        self.prog.hide()

    # ── Helpers ───────────────────────────────────────────
    def _clear(self):
        self.src_txt.clear()
        self.tgt_txt.clear()
        self.char_lbl.setText("0 chars · 0 words")
        self.speed_lbl.setText("")
        self.det_lbl.setText("")
        self.statusBar().showMessage("Cleared.")

    def _copy(self):
        txt = self.tgt_txt.toPlainText()
        if txt:
            QApplication.clipboard().setText(txt)
            self.copy_btn.setText("✓  Copied!")
            QTimer.singleShot(1800, lambda: self.copy_btn.setText("⧉  Copy"))
            self.statusBar().showMessage("Copied to clipboard.")

    def _swap(self):
        src = self.src_combo.currentText()
        tgt = self.tgt_combo.currentText()
        if src == "Auto Detect":
            detected = self.det_lbl.text().replace("Detected: ", "")
            if detected and detected in LANGUAGES:
                src = detected
            else:
                self.statusBar().showMessage("⚠  Can't swap — enable auto-detect or pick a source language.")
                return
        self.src_combo.setCurrentText(tgt)
        self.tgt_combo.setCurrentText(src)
        a = self.src_txt.toPlainText()
        b = self.tgt_txt.toPlainText()
        self.src_txt.setPlainText(b)
        self.tgt_txt.setPlainText(a)
        self.det_lbl.setText("")

    def _update_stats(self):
        txt = self.src_txt.toPlainText()
        words = len(txt.split()) if txt.strip() else 0
        self.char_lbl.setText(f"{len(txt):,} chars · {words:,} words")

    def _add_history(self, preview, src, tgt):
        self.history.insert(0, (preview, src, tgt))
        self.history = self.history[:5]

        while self.hist_row.count():
            w = self.hist_row.takeAt(0).widget()
            if w:
                w.deleteLater()

        for prev, s, t in self.history:
            label = f"{s[:3]}→{t[:3]}  {prev}…"
            chip = QPushButton(label)
            chip.setObjectName("chipBtn")
            chip.setMaximumWidth(210)
            self.hist_row.addWidget(chip)


# ══════════════════════════════════════════════════════════
#  ENTRY POINT
# ══════════════════════════════════════════════════════════
def main():
    app = QApplication(sys.argv)
    app.setApplicationName("NLP Translator Pro")
    app.setStyle("Fusion")

    p = QPalette()
    p.setColor(QPalette.Window,          QColor(C["bg"]))
    p.setColor(QPalette.WindowText,      QColor(C["text_pri"]))
    p.setColor(QPalette.Base,            QColor(C["surface"]))
    p.setColor(QPalette.AlternateBase,   QColor(C["surface2"]))
    p.setColor(QPalette.Text,            QColor(C["text_pri"]))
    p.setColor(QPalette.Button,          QColor(C["surface2"]))
    p.setColor(QPalette.ButtonText,      QColor(C["text_pri"]))
    p.setColor(QPalette.Highlight,       QColor(C["accent"]))
    p.setColor(QPalette.HighlightedText, QColor("#FFFFFF"))
    app.setPalette(p)

    win = TranslatorApp()
    win.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
