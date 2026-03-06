# ============================================================
# KELOMPOK POLA DESAIN PERANGKAT LUNAK 
# ------------------------------------------------------------
# - 2472040 / Francisco Valentino
# - 2472053 / Teofilus Juan Puapadang
# - 2272017 / Calvin Yohanis
# - 2172015 / Dave Andrew
# ============================================================

import datetime
from abc import ABC, abstractmethod

# ==========================================
# 1. FACTORY PATTERN SECTION
# ==========================================
# Berdasarkan materi Factory Pattern.pdf
# Menggunakan ABC seperti pada demo_abstract.py

class Logger(ABC):
    @abstractmethod
    def log(self, message: str) -> str:
        pass

class ConsoleLogger(Logger):
    def log(self, message: str) -> str:
        return f"[CONSOLE] {message}"

class XMLLogger(Logger):
    def log(self, message: str) -> str:
        return f"<log><msg>{message}</msg></log>"

class LoggerFactory:
    @staticmethod
    def create_logger(log_type: str) -> Logger:
        if log_type.lower() == "console":
            return ConsoleLogger()
        elif log_type.lower() == "xml":
            return XMLLogger()
        else:
            raise ValueError("Tipe logger tidak dikenal!")



# ==========================================
# 2. DECORATOR PATTERN SECTION
# ==========================================
# Berdasarkan materi Decorator Pattern.pdf

class LoggerDecorator(Logger):
    def __init__(self, wrapped_logger: Logger):
        self._wrapped_logger = wrapped_logger

    def log(self, message: str) -> str:
        return self._wrapped_logger.log(message)

class SecureDecorator(LoggerDecorator):
    def log(self, message: str) -> str:
        # Simulasi enkripsi (membalik string)
        original = self._wrapped_logger.log(message)
        return f"[SECURE] {original[::-1]}"

class TimestampDecorator(LoggerDecorator):
    def log(self, message: str) -> str:
        now = datetime.datetime.now().strftime("%H:%M:%S")
        return f"{now} | {self._wrapped_logger.log(message)}"



# ==========================================
# 3. GITHUB REPOSITORY SECTION
# ==========================================
# Menggunakan struktur Getter/Setter seperti person_student.py

class GitProject:
    def __init__(self, repo_name: str):
        self.set_repo_name(repo_name)
        self.__status = "Local"

    # Getter & Setter (Enkapsulasi)
    def get_repo_name(self) -> str:
        return self.__repo_name

    def set_repo_name(self, value: str):
        self.__repo_name = value

    def get_status(self) -> str:
        return self.__status

    # Simulasi Git Operations berdasarkan PDF Git
    def sync_to_github(self, commit_msg: str):
        print(f"\n--- Git Operations on: {self.get_repo_name()} ---")
        print(f"Executing: git add .")
        print(f"Executing: git commit -m '{commit_msg}'")
        print(f"Executing: git push origin main")
        self.__status = "Pushed to GitHub"
        print(f"Status Sekarang: {self.get_status()}")

# ==========================================
# MAIN PROGRAM
# ==========================================
def main():
    # 1. Inisialisasi Project (GitHub)
    project = GitProject("Pola-Desain-Decorator-Factory")

    # 2. Inisialisasi Logger (Factory)
    # Membuat logger dasar melalui factory
    base_logger = LoggerFactory.create_logger("console")

    # 3. Penambahan Fitur (Decorator)
    # Membungkus logger dengan keamanan dan waktu
    secure_logger = SecureDecorator(base_logger)
    final_logger = TimestampDecorator(secure_logger)

    # 4. Eksekusi & Output
    print(f"Project Name: {project.get_repo_name()}")
    print("Log Output:")
    print(final_logger.log("Akses sistem terdeteksi"))

    # 5. Push Hasil ke GitHub
    project.sync_to_github("Finalize Factory and Decorator Implementation")

if __name__ == "__main__":
    main()