import sys
import socket
import sqlite3
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton,
    QTextEdit, QLineEdit, QLabel, QTabWidget,
    QHBoxLayout
)
from PyQt5.QtCore import Qt, QThread, pyqtSignal

from head.ear import listen
from head.mouth import speak
from brain.router import handle_command
from automation.email_handler import (
    authenticate_gmail,
    get_latest_unread_email,
    generate_reply,
    send_email
)


# =============================
# INTERNET CHECK
# =============================
def has_internet():
    try:
        socket.create_connection(("8.8.8.8", 53), timeout=2)
        return True
    except OSError:
        return False


# =============================
# Worker Thread
# =============================
class Worker(QThread):
    finished = pyqtSignal(str)

    def __init__(self, command=None, voice=False):
        super().__init__()
        self.command = command
        self.voice = voice

    def run(self):
        try:
            if self.voice:
                command = listen()
            else:
                command = self.command

            if not command:
                self.finished.emit("No command detected.")
                return

            response = handle_command(command)
            speak(response)

            self.finished.emit(f"You: {command}\nJarvis: {response}")

        except Exception as e:
            self.finished.emit(f"Error: {e}")


# =============================
# Main UI
# =============================
class JarvisUI(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("JARVIS AI")
        self.setGeometry(200, 200, 700, 600)

        self.setStyleSheet("""
            QWidget { background-color: #0f0f1a; color: #00ffff; font-family: Consolas; }
            QPushButton { background-color: #111133; border: 2px solid #00ffff; padding: 8px; }
            QPushButton:hover { background-color: #001f2f; }
            QTextEdit { background-color: #000000; border: 1px solid #00ffff; }
            QLineEdit { background-color: #000000; border: 1px solid #00ffff; padding: 5px; }
        """)

        layout = QVBoxLayout()

        self.tabs = QTabWidget()
        layout.addWidget(self.tabs)

        # Create Tabs
        self.chat_tab = QWidget()
        self.mail_tab = QWidget()

        self.tabs.addTab(self.chat_tab, "Chat")
        self.tabs.addTab(self.mail_tab, "Mail")

        self.init_chat_tab()
        self.init_mail_tab()

        self.setLayout(layout)

    # =============================
    # CHAT TAB
    # =============================
    def init_chat_tab(self):
        layout = QVBoxLayout()

        self.console = QTextEdit()
        self.console.setReadOnly(True)
        layout.addWidget(self.console)

        self.input_box = QLineEdit()
        self.input_box.setPlaceholderText("Type your command...")
        layout.addWidget(self.input_box)

        btn_layout = QHBoxLayout()

        send_btn = QPushButton("Send")
        send_btn.clicked.connect(self.send_text)

        voice_btn = QPushButton("🎤 Speak")
        voice_btn.clicked.connect(self.send_voice)

        btn_layout.addWidget(send_btn)
        btn_layout.addWidget(voice_btn)

        layout.addLayout(btn_layout)

        self.chat_tab.setLayout(layout)

    def send_text(self):
        command = self.input_box.text()
        if not command:
            return

        self.input_box.clear()

        self.worker = Worker(command=command)
        self.worker.finished.connect(self.update_console)
        self.worker.start()

    def send_voice(self):
        self.worker = Worker(voice=True)
        self.worker.finished.connect(self.update_console)
        self.worker.start()

    def update_console(self, text):
        self.console.append(text)
        self.console.append("-" * 50)

    # =============================
    # MAIL TAB
    # =============================
    def init_mail_tab(self):
        layout = QVBoxLayout()

        self.mail_status = QLabel("Press 'Check Mail'")
        layout.addWidget(self.mail_status)

        self.mail_content = QTextEdit()
        layout.addWidget(self.mail_content)

        self.reply_box = QTextEdit()
        self.reply_box.setPlaceholderText("AI Drafted Reply will appear here...")
        layout.addWidget(self.reply_box)

        btn_layout = QHBoxLayout()

        check_btn = QPushButton("Check Mail")
        check_btn.clicked.connect(self.check_mail)

        send_btn = QPushButton("Send Reply")
        send_btn.clicked.connect(self.send_reply)

        btn_layout.addWidget(check_btn)
        btn_layout.addWidget(send_btn)

        layout.addLayout(btn_layout)

        self.mail_tab.setLayout(layout)

    def check_mail(self):

        if not has_internet():
            self.mail_status.setText("Offline: Loading local email...")

            conn = sqlite3.connect("jarvis_memory.db")
            cursor = conn.cursor()
            cursor.execute("SELECT subject, sender, body FROM emails ORDER BY id DESC LIMIT 1")
            result = cursor.fetchone()
            conn.close()

            if result:
                subject, sender, body = result
                self.mail_content.setText(f"Subject: {subject}\nFrom: {sender}\n\n{body}")
                draft = generate_reply(body)
                self.reply_box.setText(draft)
                speak("Draft created from local email.")
            else:
                self.mail_status.setText("No local emails available.")
            return

        try:
            authenticate_gmail()
            email_text = get_latest_unread_email()

            if not email_text:
                self.mail_status.setText("No unread emails.")
                return

            self.mail_content.setText(email_text)

            draft = generate_reply(email_text)
            self.reply_box.setText(draft)

            self.mail_status.setText("Mail fetched successfully.")
            speak("Mail checked and reply drafted.")

        except Exception as e:
            self.mail_status.setText(f"Error: {e}")

    def send_reply(self):
        reply_text = self.reply_box.toPlainText()

        if not reply_text:
            self.mail_status.setText("No reply to send.")
            return

        if not has_internet():
            self.mail_status.setText("Cannot send mail offline.")
            speak("Internet connection required to send email.")
            return

        try:
            send_email(reply_text)
            self.mail_status.setText("Email sent successfully.")
            speak("Email sent successfully.")
        except Exception as e:
            self.mail_status.setText(f"Error: {e}")


# =============================
# RUN APP
# =============================
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = JarvisUI()
    window.show()
    sys.exit(app.exec_())