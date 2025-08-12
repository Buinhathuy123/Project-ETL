import requests
import pandas as pd
import os

# Sử dụng __file__ để xác định đường dẫn tuyệt đối của thư mục scripts
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RAW_DIR = os.path.abspath(os.path.join(BASE_DIR, '..', 'raw'))

def extract_data():
    print(f"📁 Đang tạo thư mục raw tại: {RAW_DIR}")
    os.makedirs(RAW_DIR, exist_ok=True)

    url = "https://fakestoreapi.com/products"
    response = requests.get(url)

    if response.status_code != 200:
        raise Exception(f"Lỗi khi gọi API: {response.status_code}")

    data = response.json()
    df = pd.DataFrame(data)
    df = df[['id', 'title', 'price', 'category', 'rating']]
    df['rate'] = df['rating'].apply(lambda x: x['rate'])
    df['count'] = df['rating'].apply(lambda x: x['count'])
    df.drop(columns='rating', inplace=True)

    output_path = os.path.join(RAW_DIR, 'products_raw.csv')
    df.to_csv(output_path, index=False)
    print(f"✅ Dữ liệu đã được lưu vào: {output_path}")
    
if __name__ == "__main__":
    extract_data()