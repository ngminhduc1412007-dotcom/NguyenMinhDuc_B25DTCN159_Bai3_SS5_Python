# input: số lượng phòng học int, hàng ghế trong phòng int, số ghế mỗi hàng int
# output: sơ đồ dạng dấu *

# giải pháp
# nhập số lượng phòng
# kiểm tra hợp lệ
# duyệt từng phòng bằng vòng lặp
# nhập: số hàng, số ghế
# kiểm tra dữ liệu: <= 0 thì hoặc > 10 dừng chương trình
# nếu hợp lệ thì dùng vòng lặp lồng nhau để in sơ đồ ghế

# mã giả 
# bắt đầu
# nhập số phòng học
# nếu âm
    # không họp lệ
    # kết thúc
# lặp từng phòng
    # nhập hàng và nhập ghế
    # nếu âm
        # không họp lệ
        # bỏ qua phòng
    # nếu > 10
        # quá lớn 
        # kết thúc
    # in tiêu để
    # lặp theo số hàng
        # in ra sơ đồ
# kết thúc

# code hoàn chỉnh
room_count = int(input("Nhập số lượng phòng học: "))
if room_count <= 0:
    print("Số lượng phòng học không hợp lệ")
else:
    for room in range(1, room_count + 1):
        print(f"--- Phòng học {room} ---")
        row_count = int(input("Nhập số hàng ghế: "))
        seat_count = int(input("Nhập số ghế trên mỗi hàng: "))

        if row_count <= 0 or seat_count <= 0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue

        if row_count > 10 or seat_count > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break

        print("Sơ đồ chỗ ngồi:")
        for row in range(row_count):
            print("*" * seat_count)