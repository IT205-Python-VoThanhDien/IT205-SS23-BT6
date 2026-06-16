from datetime import datetime

def evaluate_flex_time(attendance_book):
    print("\n--- ĐÁNH GIÁ VI PHẠM ---")
    for record in attendance_book:
        clock_in_str, clock_out_str = record["times"]
        if clock_out_str is None:
            continue
            
        in_time = datetime.strptime(clock_in_str, "%H:%M")
        out_time = datetime.strptime(clock_out_str, "%H:%M")
        limit_time = datetime.strptime("10:00", "%H:%M")
        
        if in_time > limit_time:
            print(f"{record['id']} - Vi phạm: Đến muộn quá 90 phút.")
        else:
            duration = out_time - in_time
            total_hours = duration.total_seconds() / 3600
            if total_hours < 9:
                print(f"{record['id']} - Vi phạm: Về sớm, chưa hoàn thành đủ 9 tiếng bù giờ.")
            else:
                print(f"{record['id']} - Hợp lệ: Hoàn thành ca làm việc.")