def clock_in(attendance_book):
    emp_id = input("Nhập mã nhân viên: ").strip().upper()
    for record in attendance_book:
        if record["id"] == emp_id:
            print("Lỗi: Mã nhân viên đã tồn tại!")
            return
            
    name = input("Nhập tên nhân viên: ").strip()
    time_in = input("Nhập giờ vào (HH:MM): ").strip()
    
    attendance_book.append({
        "id": emp_id,
        "name": name,
        "times": (time_in, None)
    })
    print(f"Thành công: Đã ghi nhận {emp_id} chấm công vào lúc {time_in}!")

def clock_out(attendance_book):
    emp_id = input("Nhập mã nhân viên: ").strip().upper()
    for record in attendance_book:
        if record["id"] == emp_id:
            time_out = input("Nhập giờ ra (HH:MM): ").strip()
            old_in = record["times"][0]
            record["times"] = (old_in, time_out)
            print(f"Thành công: Đã ghi nhận {emp_id} chấm công ra lúc {time_out}!")
            return
            
    print("Lỗi: Không tìm thấy mã nhân viên!")