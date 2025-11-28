from PyQt5.QtWidgets import *
from PyQt5.QtCore import Qt
from ai_service import ask_ai, transcribe, tts
from audio_service import record_audio, play_audio
from database import save_message, start_session

class AssistantGUI(QMainWindow):
    def __init__(self):
        super().__init__()

        self.session_id = start_session(1)
        self.setWindowTitle("VoiceAI Assistant")
        self.setMinimumSize(700, 500)

        self.text_area = QTextEdit()
        self.text_area.setReadOnly(True)

        self.record_btn = QPushButton("🎤 Записать голос")
        self.record_btn.clicked.connect(self.record)

        self.clear_btn = QPushButton("🧹 Очистить")
        self.clear_btn.clicked.connect(lambda: self.text_area.clear())

        layout = QVBoxLayout()
        layout.addWidget(self.text_area)
        layout.addWidget(self.record_btn)
        layout.addWidget(self.clear_btn)

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

    def record(self):
        audio = record_audio()
        text = transcribe(audio)
        save_message(self.session_id, "user", text, audio)
        self.text_area.append(f"Вы: {text}")

        reply = ask_ai(text)
        reply_audio = tts(reply)
        play_audio(reply_audio)
        save_message(self.session_id, "ai", reply, reply_audio)
        self.text_area.append(f"ИИ: {reply}")
