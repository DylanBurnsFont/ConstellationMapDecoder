from ui_braille_decoder import Ui_BrailleDecoderWindow
from PySide6.QtWidgets import QApplication, QMainWindow
import sys
from PySide6.QtGui import QPalette, QColor
from PySide6.QtCore import Qt
from itertools import combinations, product

letters = {
    "*-----": 'A',
    "**----": 'B',
    "*--*--": 'C',
    "*--**-": 'D',
    "*---*-": 'E',
    "**-*--": 'F',
    "**-**-": 'G',
    "**--*-": 'H',
    "-*-*--": 'I',
    "-*-**-": 'J',
    "*-*---": 'K',
    "***---": 'L',
    "*-**--": 'M',
    "*-***-": 'N',
    "*-*-*-": 'O',
    "****--": 'P',
    "*****-": 'Q',
    "***-*-": 'R',
    "-***--": 'S',
    "-****-": 'T',
    "*-*--*": 'U',
    "***--*": 'V',
    "-*-***": 'W',
    "*-**-*": 'X',
    "*-****": 'Y',
    "*-*-**": 'Z',
}

class BraileDecoder(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_BrailleDecoderWindow()
        self.ui.setupUi(self)
        self.setWindowTitle("Braille Decoder")
        self.ui.btnDecode.clicked.connect(self.decodeBraille)
        self.ui.btnClear.clicked.connect(self.clearInput)
        self.boxes = [self.ui.chkL1Dot1, self.ui.chkL1Dot2, self.ui.chkL1Dot3,
                 self.ui.chkL1Dot4, self.ui.chkL1Dot5, self.ui.chkL1Dot6,
                 self.ui.chkL2Dot1, self.ui.chkL2Dot2, self.ui.chkL2Dot3,
                 self.ui.chkL2Dot4, self.ui.chkL2Dot5, self.ui.chkL2Dot6]

    def _cell_pattern_from_columns(self, left_col, right_col):
        bits = left_col + right_col
        return "".join("*" if dot else "-" for dot in bits)

    def _read_observed_columns(self):
        # 4 visible columns (3 rows each): L1-left, L1-right, L2-left, L2-right
        return [
            [self.ui.chkL1Dot1.isChecked(), self.ui.chkL1Dot2.isChecked(), self.ui.chkL1Dot3.isChecked()],
            [self.ui.chkL1Dot4.isChecked(), self.ui.chkL1Dot5.isChecked(), self.ui.chkL1Dot6.isChecked()],
            [self.ui.chkL2Dot1.isChecked(), self.ui.chkL2Dot2.isChecked(), self.ui.chkL2Dot3.isChecked()],
            [self.ui.chkL2Dot4.isChecked(), self.ui.chkL2Dot5.isChecked(), self.ui.chkL2Dot6.isChecked()],
        ]

    def _decode_two_letters(self, observed_columns):
        c1 = self._cell_pattern_from_columns(observed_columns[0], observed_columns[1])
        c2 = self._cell_pattern_from_columns(observed_columns[2], observed_columns[3])

        if c1 in letters and c2 in letters:
            return letters[c1] + letters[c2]
        return None

    def _generate_three_letter_candidates(self, observed_columns):
        candidates = set()

        # Build all 6-column layouts for 3 cells while preserving observed order.
        for observed_slots in combinations(range(6), 4):
            missing_slots = [idx for idx in range(6) if idx not in observed_slots]

            for virtual_cols in product([False, True], repeat=6):
                cols = [None] * 6

                observed_idx = 0
                for slot in observed_slots:
                    cols[slot] = observed_columns[observed_idx]
                    observed_idx += 1

                # Each missing slot is an unknown column of 3 dots.
                for col_index, slot in enumerate(missing_slots):
                    start = col_index * 3
                    cols[slot] = [
                        virtual_cols[start],
                        virtual_cols[start + 1],
                        virtual_cols[start + 2],
                    ]

                p1 = self._cell_pattern_from_columns(cols[0], cols[1])
                p2 = self._cell_pattern_from_columns(cols[2], cols[3])
                p3 = self._cell_pattern_from_columns(cols[4], cols[5])

                if p1 in letters and p2 in letters and p3 in letters:
                    candidates.add(letters[p1] + letters[p2] + letters[p3])

        return sorted(candidates)
        
    def decodeBraille(self):
        observed_columns = self._read_observed_columns()

        decoded_two = self._decode_two_letters(observed_columns)
        if decoded_two is not None:
            self.ui.lineEditOutput.setText(decoded_two)
            self.ui.labelStatus.setText("Decoded as 2 letters.")
            return

        three_letter_candidates = self._generate_three_letter_candidates(observed_columns)

        if not three_letter_candidates:
            self.ui.lineEditOutput.clear()
            self.ui.labelStatus.setText("No valid 2-letter decode and no 3-letter candidates found.")
            return

        # Show one candidate in output (field max length is 3), list more in status.
        self.ui.lineEditOutput.setText(three_letter_candidates[0])
        if len(three_letter_candidates) == 1:
            self.ui.labelStatus.setText("2-letter decode failed. Found 1 valid 3-letter combination.")
        else:
            preview = ", ".join(three_letter_candidates[:8])
            suffix = " ..." if len(three_letter_candidates) > 8 else ""
            self.ui.labelStatus.setText(
                f"2-letter decode failed. Found {len(three_letter_candidates)} 3-letter combinations: {preview}{suffix}"
            )

    def clearInput(self):
        for box in self.boxes:
            box.setChecked(False)
        self.ui.lineEditOutput.clear()
        self.ui.labelStatus.setText("Ready")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    app.setStyle("Fusion")

    # Set a light palette
    light_palette = QPalette()

    light_palette.setColor(QPalette.Window, QColor(240, 240, 240))
    light_palette.setColor(QPalette.WindowText, Qt.black)
    light_palette.setColor(QPalette.Base, Qt.white)
    light_palette.setColor(QPalette.AlternateBase, QColor(225, 225, 225))
    light_palette.setColor(QPalette.ToolTipBase, Qt.white)
    light_palette.setColor(QPalette.ToolTipText, Qt.black)
    light_palette.setColor(QPalette.Text, Qt.black)
    light_palette.setColor(QPalette.Button, QColor(240, 240, 240))
    light_palette.setColor(QPalette.ButtonText, Qt.black)
    light_palette.setColor(QPalette.BrightText, Qt.red)
    light_palette.setColor(QPalette.Link, QColor(0, 120, 215))
    light_palette.setColor(QPalette.Highlight, QColor(0, 120, 215))
    light_palette.setColor(QPalette.HighlightedText, Qt.white)

    app.setPalette(light_palette)
    window = BraileDecoder()
    window.show()
    sys.exit(app.exec())