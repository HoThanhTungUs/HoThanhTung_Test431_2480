import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from PyQt5 import uic
import os

# Nhập thuật toán Rail Fence từ file railfence_cipher.py cùng cấp
from railfence_cipher import RailFenceCipher

class RailFenceApp(QMainWindow):
    def __init__(self):
        super(RailFenceApp, self).__init__()
        
        # Lấy đường dẫn tuyệt đối của file ui để tránh lỗi FileNotFoundError
        current_dir = os.path.dirname(os.path.abspath(__file__))
        ui_path = os.path.join(current_dir, 'ui_main.ui')
        
        # Nạp giao diện .ui từ Qt Designer
        uic.loadUi(ui_path, self)
        
        # Khởi tạo class thuật toán
        self.cipher = RailFenceCipher()
        
        # Kết nối sự kiện click chuột của nút bấm với hàm xử lý
        self.btn_encrypt.clicked.connect(self.process_encrypt)
        self.btn_decrypt.clicked.connect(self.process_decrypt)

    def process_encrypt(self):
        # Lấy dữ liệu từ giao diện (Chỉ lấy văn bản và khóa, không lấy tên sản phẩm)
        text = self.txt_input.toPlainText().strip()
        key_str = self.txt_key.text()
        
        if not text:
            QMessageBox.warning(self, "Thông báo", "Vui lòng nhập văn bản cần mã hóa!")
            return
            
        try:
            key = int(key_str)
        except ValueError:
            QMessageBox.warning(self, "Lỗi", "Số đường ray (Key) phải là số nguyên!")
            return
            
        # Chạy trực tiếp thuật toán mã hóa hàng rào
        result = self.cipher.rail_fence_encrypt(text, key)
        self.txt_output.setPlainText(result)

    def process_decrypt(self):
        # Lấy văn bản cần giải mã từ ô nhập
        text = self.txt_input.toPlainText().strip()
        key_str = self.txt_key.text()
        
        if not text:
            QMessageBox.warning(self, "Thông báo", "Vui lòng nhập văn bản cần giải mã!")
            return
            
        try:
            key = int(key_str)
        except ValueError:
            QMessageBox.warning(self, "Lỗi", "Số đường ray (Key) phải là số nguyên!")
            return
            
        # Chạy trực tiếp thuật toán giải mã hàng rào
        result = self.cipher.rail_fence_decrypt(text, key)
        self.txt_output.setPlainText(result)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = RailFenceApp()
    window.show()
    sys.exit(app.exec_())