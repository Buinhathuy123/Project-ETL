import pandas as pd
import mysql.connector
import os

# Xác định đường dẫn thư mục processed nằm trong dags/
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROCESSED_DIR = os.path.abspath(os.path.join(BASE_DIR, '..', 'processed'))

def load_to_mysql():
    processed_path = os.path.join(PROCESSED_DIR, 'products_clean.csv')
    
    if not os.path.exists(processed_path):
        raise FileNotFoundError(f"Không tìm thấy file: {processed_path}")
    
    df = pd.read_csv(processed_path)

    # Kết nối MySQL
    conn = mysql.connector.connect(
        host='localhost',
        user='paladincuavua',               # 🔁 sửa nếu bạn dùng user khác
        password='lienquanmoba123',  # 🔁 thay mật khẩu MySQL của bạn
        database='retail_db'
    )
    cursor = conn.cursor()

    # Tạo bảng nếu chưa tồn tại
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INT PRIMARY KEY,
            title VARCHAR(255),
            price FLOAT,
            category VARCHAR(100),
            rate FLOAT,
            count INT,
            price_category VARCHAR(20)
        )
    """)

    # Chèn dữ liệu
    for _, row in df.iterrows():
        cursor.execute("""
            REPLACE INTO products (id, title, price, category, rate, count, price_category)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, tuple(row))

    conn.commit()
    cursor.close()
    conn.close()
    print("✅ Dữ liệu đã được load vào MySQL thành công.")

# Gọi hàm nếu chạy trực tiếp
if __name__ == "__main__":
    load_to_mysql()
