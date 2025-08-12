import pandas as pd
import os

# Xác định đường dẫn thư mục cha chứa raw/processed
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RAW_DIR = os.path.abspath(os.path.join(BASE_DIR, '..', 'raw'))
PROCESSED_DIR = os.path.abspath(os.path.join(BASE_DIR, '..', 'processed'))

def transform_data():
    raw_path = os.path.join(RAW_DIR, 'products_raw.csv')

    # Kiểm tra file tồn tại
    if not os.path.exists(raw_path):
        raise FileNotFoundError(f"Không tìm thấy file: {raw_path}")

    # Đọc dữ liệu
    df = pd.read_csv(raw_path)

    # --- Làm sạch dữ liệu ---
    df.dropna(inplace=True)
    df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]

    # --- Tính toán thêm ---
    def categorize_price(price):
        if price < 20:
            return 'low'
        elif price < 100:
            return 'medium'
        else:
            return 'high'

    df['price_category'] = df['price'].apply(categorize_price)

    # Tạo thư mục processed nếu chưa có
    os.makedirs(PROCESSED_DIR, exist_ok=True)

    # Lưu file kết quả
    processed_path = os.path.join(PROCESSED_DIR, 'products_clean.csv')
    df.to_csv(processed_path, index=False)
    print(f"✅ Dữ liệu đã được transform và lưu vào: {processed_path}")

# Gọi hàm khi chạy trực tiếp
if __name__ == "__main__":
    transform_data()
