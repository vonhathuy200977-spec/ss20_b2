# Nguyên nhân: Lỗi này xảy ra khi chương trình cố gắng truy cập vào một chỉ số (index) không tồn tại trong Tuple.

# Chi tiết với từng tuyển thủ:

# Với Levi: Dữ liệu đầu vào là một Tuple có đầy đủ 3 phần tử ("Levi", 120, 2500). Do đó, dòng code r = p[2] (lấy phần tử ở vị trí index số 2, tức là MMR) hoạt động hoàn toàn bình thường.

# Với SofM: Do API bị lỗi mạng nên dữ liệu trả về chỉ có 2 phần tử là ("SofM", 150). Trong Python, chỉ số của Tuple này chỉ chạy từ 0 đến 1. Khi vòng lặp chạy đến SofM và gọi lệnh r = p[2], hệ thống không tìm thấy phần tử thứ 3 đâu cả, dẫn đến lỗi sập chương trình ngay lập tức.


# Nếu sửa dữ liệu của SofM để chương trình chạy tiếp, khi đến lượt Optimus ("Optimus", 100, "N/A"), chương trình sẽ sập ở dòng tính toán tiền thưởng: b = (m * 10) + (int(r) * 0.5).

# Tên lỗi (Exception): ValueError.

# Lý do: Biến r lúc này đang nhận giá trị là một chuỗi ký tự "N/A". Hàm int() trong Python không thể ép kiểu một chuỗi chữ thuần túy sang số nguyên được, vì vậy nó sẽ ném ra lỗi ValueError: invalid literal for int() with base 10: 'N/A'.Khi chèn thêm lệnh print("Đang xử lý:", p) ngay đầu vòng lặp, dòng chữ này sẽ được in ra console ngay trước khi các dòng code xử lý logic phía dưới chạy.

# Lợi ích: Khi chương trình bị sập, bạn chỉ cần nhìn vào dòng Đang xử lý:... cuối cùng hiển thị trên Console là biết ngay hệ thống đang "chết" ở dữ liệu của tuyển thủ nào (SofM hay Optimus). Từ đó giúp khoanh vùng dữ liệu lỗi nhanh chóng thay vì phải mò mẫm đoán mò giữa hàng nghìn dòng log.Đánh giá: Cách đặt tên biến hiện tại (ds, p, t, m, r, b) quá ngắn gọn, tối nghĩa và vi phạm nghiêm trọng nguyên tắc Clean Code. Nó làm code cực kỳ khó đọc, khó bảo trì khi dự án phình to ra.Đề xuất thay đổi (Rõ ràng, tường minh):ds $\rightarrow$ player_records (Danh sách hồ sơ tuyển thủ)p $\rightarrow$ record hoặc player (Hồ sơ của từng tuyển thủ)t $\rightarrow$ name hoặc player_name (Tên tuyển thủ)m $\rightarrow$ matches (Số trận đã chơi)r $\rightarrow$ mmr (Điểm MMR)b $\rightarrow$ bonus hoặc bonus_rp (Tiền thưởng RP)

player_records = [
    ("Levi", 120, 2500),  
    ("SofM", 150),         
    ("Optimus", 100, "N/A"), 
    ("Kiaya", 110, 2600)     
]

def calculate_bonus(matches: int, mmr: int) -> float:
    """
    Hàm chuyên biệt để tính toán tiền thưởng RP dựa trên số trận và điểm MMR.
    Áp dụng nguyên tắc Đơn nhiệm (Single Responsibility Principle).
    """
    return (matches * 10) + (int(mmr) * 0.5)

def process_end_of_season_bonus(records):
    """
    Duyệt qua danh sách tuyển thủ, xử lý dữ liệu và in kết quả thưởng RP.
    Có cơ chế bẫy lỗi try...except để bảo vệ hệ thống không bị crash.
    """
    print("--- BẢNG TÍNH THƯỞNG RP ---")
    
    for record in records:
        
        try:

            player_name = record[0] 
            
            matches = record[1]
            mmr = record[2]  
            
            bonus_rp = calculate_bonus(matches, mmr)
            print(f"Tuyển thủ {player_name} nhận được {bonus_rp} RP")
            
        except IndexError:
            # Bẫy lỗi thiếu thông tin trong Tuple
            print(f"[{player_name}]: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue
            
        except ValueError:
            print(f"[{player_name}]: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue

if __name__ == "__main__":
    process_end_of_season_bonus(player_records)















