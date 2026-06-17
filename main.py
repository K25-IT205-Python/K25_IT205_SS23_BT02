# tác hại của việc from datetime import * là gây tốn tài nguyên máy và dễ gây xung đột 
# nếu trong mã nguồn có một biến global tên là time = 120 thì nó sẽ bị ghi đè lên với lớp tiem của thư viện datetime
# Thư viện os cung cấp hàm nào tối ưu hơn os.mkdir(), đó là hàm os.makedirs()
'''rikkei_media/
│
├── main.py
│
├── storage/
│   ├── __init__.py
│   ├── disk_manager.py
│   └── io_helper.py
│
├── analytics/
│   ├── __init__.py
│   └── time_validator.py
│
└── media_vault/'''

import datetime # Gây ô nhiễm không gian tên (Name collision)
import os
import math
from storage.disk_manager import calculate_disk_blocks
from storage.io_helper import safe_create_dir
from analytics.time_validator import parse_and_inspect_date
# Danh sách tệp tin truyền về từ phòng hậu kỳ
raw_files = [
    {"filename": "pod_ep1.mp3", "size_bytes": 4500, "duration_sec": 180, "upload_at": "2026-06-10"}, # Hợp lệ
    {"filename": "movie_trailer.mp4", "size_bytes": 105000, "duration_sec": 145, "upload_at": "2026-06-31"}, # Sai ngày (Tháng 6 chỉ có 30 ngày -> ValueError)
    {"filename": "clip_short.mp4", "size_bytes": 8200, "duration_sec": 15, "upload_at": "2026-05-15"} # Hợp lệ
]

# Code xử lý dồn cục, đặt tên biến tối nghĩa
for file in raw_files:

    blocks= calculate_disk_blocks(file["size_bytes"])
    
    safe_create_dir("media_vault")
    
    upload_date= parse_and_inspect_date(file["upload_at"])

    print(
        f"[SUCCESS] "
        f"File: {file.get('filename')} | "
        f"Blocks: {blocks} | "
        f"Upload Date: {upload_date}"
    )