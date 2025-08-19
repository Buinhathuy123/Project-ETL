Retail ETL Pipeline Project

📋 MÔ TẢ DỰ ÁN

Pipeline ETL (Extract-Transform-Load) tự động để thu thập, xử lý và lưu trữ dữ liệu sản phẩm từ FakeStore API vào cơ sở dữ liệu MySQL. Dự án sử dụng Apache Airflow để lập lịch và quản lý quy trình ETL.

⚙️ CHỨC NĂNG CHÍNH
1. Extract (Trích xuất):

       Gọi API FakeStore để lấy dữ liệu sản phẩm
      
       Lưu dữ liệu thô vào thư mục raw/
      
       Trích xuất các trường: id, title, price, category, rating

2. Transform (Biến đổi):
   
        Làm sạch dữ liệu: xử lý missing values, chuẩn hóa tên cột
        
        Phân loại giá sản phẩm: low (<20), medium (20-100), high (>100)
        
        Tách rating thành rate và count

3. Load (Tải)

        Kết nối MySQL và tạo bảng products
        
        Import dữ liệu đã xử lý vào database
        
        Sử dụng REPLACE để update dữ liệu trùng lặp

🛠️ Công nghệ sử dụng

    Apache Airflow: Orchestration pipeline
    
    Python 3.x: Ngôn ngữ lập trình chính
    
    Pandas: Xử lý dữ liệu
    
    MySQL: Lưu trữ dữ liệu
    
    Requests: Gọi API

📦 Cài đặt

1. Cài đặt dependencies:

       pip install apache-airflow pandas mysql-connector-python requests
2. Khởi động Airflow:

        airflow db init
        airflow webserver --port 8080
        airflow scheduler
3. Cấu hình MySQL:

        CREATE DATABASE retail_db;
🚀 Sử dụng

    Đặt DAG file vào thư mục dags/ của Airflow
    
    Kích hoạt DAG trong Airflow UI
    
    Pipeline sẽ chạy tự động theo lịch daily

📊 Output

Dữ liệu sau ETL được lưu vào:

--File CSV: raw/products_raw.csv và processed/products_clean.csv
    
--MySQL table: retail_db.products với schema:

          id (INT)
          
          title (VARCHAR)
          
          price (FLOAT)
         
          category (VARCHAR)
          
          rate (FLOAT)
          
          count (INT)
          
          price_category (VARCHAR)

⚡ Lịch chạy

Pipeline chạy tự động mỗi ngày (daily schedule) để cập nhật dữ liệu sản phẩm mới nhất.

🔧 Tùy chỉnh

Thay đổi thông số kết nối MySQL trong load.py:

    host='localhost'
    user='your_username'
    password='your_password'
    database='retail_db'
📝 Ghi chú

      Đảm bảo MySQL server đang chạy trước khi execute load task
      
      Kiểm tra kết nối internet để gọi API thành công
      
      DAG được config để không catchup (catchup=False)
