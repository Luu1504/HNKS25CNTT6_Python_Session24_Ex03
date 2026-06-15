import sys

# ==================== ĐỊNH NGHĨA CLASS MEMBERCARD ====================
class MemberCard:
    # Class Attribute: Tỷ giá chung toàn hệ thống
    point_value_vnd = 1000

    def __init__(self, card_id, name):
        self.card_id = card_id.strip().upper()
        self.name = name.strip().title()
        self.__points = 0          # Private Attribute (Đóng gói)
        self.__tier = "Standard"    # Private Attribute (Đóng gói)

    # Property (Getter) để đọc Điểm (Bẫy 1: Không viết Setter)
    @property
    def points(self):
        return self.__points

    # Property (Getter) để đọc Hạng thẻ
    @property
    def tier(self):
        return self.__tier

    # Instance Method: Tích điểm khi mua hàng
    def earn_points(self, bill_amount):
        points_earned = int(bill_amount // 10000) # Lấy phần nguyên: 10,000 VNĐ = 1 điểm
        self.__points += points_earned
        
        # Tự động thăng hạng lên VIP nếu đủ điểm
        if self.__points >= 100 and self.__tier == "Standard":
            self.__tier = "VIP"
            print("\n🎉 Chúc mừng! Khách hàng đã được nâng hạng lên VIP.")
            
        return points_earned

    # Instance Method: Tiêu điểm đổi ưu đãi
    def redeem_points(self, points_to_use):
        # Bẫy 3: Kiểm tra số điểm muốn tiêu có hợp lệ không
        if points_to_use <= 0 or points_to_use > self.__points:
            return False, 0
            
        # Tính tiền giảm giá dựa trên Class Attribute (point_value_vnd)
        discount_amount = points_to_use * MemberCard.point_value_vnd
        self.__points -= points_to_use
        return True, discount_amount

    # Class Method: Cập nhật tỷ giá quy đổi điểm cho toàn hệ thống
    @classmethod
    def update_point_value(cls, new_value):
        cls.point_value_vnd = new_value

    # Static Method: Kiểm tra định dạng mã thẻ (Bẫy 2)
    @staticmethod
    def is_valid_card_id(card_id):
        # Kiểm tra độ dài bắt buộc phải bằng 4 (Ví dụ: "RC01")
        if len(card_id) != 4:
            return False
        # Phải bắt đầu bằng 2 ký tự "RC"
        if not card_id.startswith("RC"):
            return False
        # 2 ký tự cuối bắt buộc phải là số
        if not card_id[2:].isdigit():
            return False
        return True


# ==================== CÁC HÀM ĐIỀU PHỐI CHỨC NĂNG ====================
def find_card(card_id, database):
    """Hàm phụ trợ tìm kiếm thẻ trong danh sách."""
    for card in database:
        if card.card_id == card_id:
            return card
    return None


# ==================== HÀM CHẠY CHÍNH (MAIN) ====================
def main():
    # Khởi tạo Mock Data dữ liệu ban đầu gồm các Object MemberCard
    cards_database = [
        MemberCard("RC01", "Nguyen Van A"),
        MemberCard("RC02", "Tran Thi B")
    ]
    
    # Kích hoạt sẵn một số điểm để dễ test chức năng
    cards_database[0].earn_points(1500000) # RC01 có 150 điểm -> VIP
    cards_database[1].earn_points(200000)  # RC02 có 20 điểm -> Standard

    while True:
        print("\n===== HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE =====")
        print("1. Xem danh sách thẻ thành viên")
        print("2. Đăng ký thẻ mới")
        print("3. Khách mua hàng (Tích điểm)")
        print("4. Khách dùng điểm (Đổi ưu đãi)")
        print("5. Cập nhật tỷ giá quy đổi điểm (Hệ thống)")
        print("6. Thoát chương trình")
        print("==================================================")
        
        # Bẫy 4: Chặn nhập rác vào Menu chính
        try:
            choice = int(input("Chọn chức năng (1-6): ").strip())
        except ValueError:
            print("Chức năng không hợp lệ! Vui lòng chỉ nhập số từ 1 đến 6.")
            continue

        match choice:
            case 1:
                print("\n--- DANH SÁCH THẺ THÀNH VIÊN ---")
                if not cards_database:
                    print("Hệ thống hiện tại chưa có thẻ nào.")
                else:
                    for i, card in enumerate(cards_database):
                        # Đọc thuộc tính private một cách an toàn thông qua các @property (.points, .tier)
                        print(f"{i + 1}. Mã: {card.card_id} | Tên: {card.name:<18} | Điểm: {card.points:<5} | Hạng: {card.tier}")
            
            case 2:
                print("\n--- ĐĂNG KÝ THẺ THÀNH VIÊN MỚI ---")
                card_id = input("Nhập mã thẻ: ").strip().upper()
                
                # Gọi Static Method trực tiếp từ Class để kiểm tra định dạng
                if not MemberCard.is_valid_card_id(card_id):
                    print("Lỗi: Mã thẻ sai định dạng! (Phải có dạng RCxx, ví dụ: RC03, chữ thường tự viết hoa).")
                    continue
                    
                # Kiểm tra trùng mã trong database
                if find_card(card_id, cards_database) is not None:
                    print("Mã thẻ đã tồn tại trong hệ thống!\nVui lòng kiểm tra lại.")
                    continue
                    
                name = input("Nhập tên khách hàng: ").strip()
                if name == "":
                    print("Tên khách hàng không được để trống!")
                    continue
                    
                # Khởi tạo đối tượng mới và nạp vào database
                new_card = MemberCard(card_id, name)
                cards_database.append(new_card)
                
                print("\nĐăng ký thẻ thành viên thành công!")
                print(f"Mã thẻ: {new_card.card_id}\nTên khách hàng: {new_card.name}")
                print(f"Điểm ban đầu: {new_card.points}\nHạng thẻ: {new_card.tier}")
            
            case 3:
                print("\n--- KHÁCH MUA HÀNG - TÍCH ĐIỂM ---")
                card_id = input("Nhập mã thẻ: ").strip().upper()
                card = find_card(card_id, cards_database)
                
                if card is None:
                    print("Không tìm thấy mã thẻ này trong hệ thống!")
                    continue
                    
                try:
                    bill_amount = int(input("Nhập tổng tiền hóa đơn: ").strip())
                    if bill_amount <= 0:
                        print("Số tiền hóa đơn phải lớn hơn 0!")
                        continue
                except ValueError:
                    print("Số tiền hóa đơn phải là số nguyên hợp lệ!")
                    continue
                    
                # Gọi Instance Method của đối tượng
                points_earned = card.earn_points(bill_amount)
                
                print(f"\nKhách hàng: {card.name}")
                print(f"Hóa đơn: {bill_amount:,} VNĐ")
                print(f"Số điểm được tích: {points_earned}")
                print(f"Tổng điểm hiện tại: {card.points}")
                print(f"Hạng thẻ hiện tại: {card.tier}")
            
            case 4:
                print("\n--- KHÁCH DÙNG ĐIỂM - ĐỔI ƯU ĐÃI ---")
                print(f"Tỷ giá hiện tại là: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
                card_id = input("Nhập mã thẻ: ").strip().upper()
                card = find_card(card_id, cards_database)
                
                if card is None:
                    print("Không tìm thấy mã thẻ này trong hệ thống!")
                    continue
                    
                try:
                    points_to_use = int(input("Nhập số điểm muốn sử dụng: ").strip())
                except ValueError:
                    print("Số điểm phải là số nguyên!")
                    continue
                    
                # Gọi Instance Method trả về bộ kết quả (Thành công/Thất bại, Tiền giảm)
                success, discount = card.redeem_points(points_to_use)
                
                if success:
                    print(f"\nĐã trừ {points_to_use} điểm.")
                    print(f"Khách hàng được giảm giá {discount:,} VNĐ vào hóa đơn!")
                    print(f"Số điểm còn lại: {card.points}")
                    print(f"Hạng thẻ hiện tại: {card.tier}")
                else:
                    print("\nKhông thể đổi điểm!")
                    print("Số điểm muốn sử dụng vượt quá số điểm hiện có hoặc không hợp lệ.")
                    print(f"Điểm hiện tại của khách: {card.points}")
                    print(f"Số điểm sau giao dịch (giữ nguyên): {card.points}")
            
            case 5:
                print("\n--- CẬP NHẬT TỶ GIÁ QUY ĐỔI ĐIỂM ---")
                print(f"Tỷ giá hiện tại: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
                
                try:
                    new_value = int(input("Nhập tỷ giá mới cho 1 điểm: ").strip())
                    if new_value <= 0:
                        print("Tỷ giá mới phải lớn hơn 0!")
                        continue
                except ValueError:
                    print("Tỷ giá phải là số nguyên hợp lệ!")
                    continue
                    
                # Gọi Class Method để thay đổi giá trị gốc của chiếc khuôn Class
                MemberCard.update_point_value(new_value)
                print("\nCập nhật tỷ giá thành công!")
                print(f"Tỷ giá mới: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
            
            case 6:
                print("Cảm ơn bạn đã sử dụng hệ thống thẻ thành viên Rikkei Coffee!")
                sys.exit(0)
                
            case _:
                print("Chức năng không hợp lệ. Vui lòng chọn số từ 1 đến 6.")

if __name__ == "__main__":
    main()