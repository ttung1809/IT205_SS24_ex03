class MemberCard:
    """Class quản lý thẻ thành viên Rikkei Coffee."""

    point_value_vnd = 1000

    def __init__(self, card_id, name, points=0):
        self.card_id = card_id
        self.name = name.title()
        self.__points = points
        self.__tier = "Standard"

        self.__update_tier()

    @property
    def points(self):
        """Getter đọc điểm."""
        return self.__points

    @property
    def tier(self):
        """Getter đọc hạng thẻ."""
        return self.__tier

    def __update_tier(self):
        """Cập nhật hạng thẻ dựa trên điểm."""
        if self.__points >= 100:
            self.__tier = "VIP"
        else:
            self.__tier = "Standard"

    def earn_points(self, bill_amount):
        """Tích điểm khi khách mua hàng."""
        if not isinstance(bill_amount, int) or bill_amount <= 0:
            print("Tổng tiền hóa đơn không hợp lệ!")
            return 0

        earned_points = bill_amount // 10000
        old_tier = self.__tier

        self.__points += earned_points
        self.__update_tier()

        print(f"Khách hàng: {self.name}")
        print(f"Hóa đơn: {bill_amount:,} VNĐ")
        print(f"Số điểm được tích: {earned_points}")
        print(f"Tổng điểm hiện tại: {self.__points}")

        if old_tier != "VIP" and self.__tier == "VIP":
            print("Chúc mừng! Khách hàng đã được nâng hạng lên VIP.")

        print(f"Hạng thẻ hiện tại: {self.__tier}")

        return earned_points

    def redeem_points(self, points_to_use):
        """Đổi điểm lấy ưu đãi."""
        if not isinstance(points_to_use, int) or points_to_use <= 0:
            print("Không thể đổi điểm!")
            print("Số điểm muốn sử dụng không hợp lệ.")
            return 0

        if points_to_use > self.__points:
            print("Không thể đổi điểm!")
            print("Số điểm muốn sử dụng vượt quá số điểm hiện có.")
            print(f"Điểm hiện tại của khách: {self.__points}")
            print("Điểm cũ được giữ nguyên:")
            print(f"Số điểm sau giao dịch: {self.__points}")
            return 0

        discount = points_to_use * MemberCard.point_value_vnd
        self.__points -= points_to_use
        self.__update_tier()

        print(f"Đã trừ {points_to_use} điểm.")
        print(f"Khách hàng được giảm giá {discount:,} VNĐ vào hóa đơn!")
        print(f"Số điểm còn lại: {self.__points}")
        print(f"Hạng thẻ hiện tại: {self.__tier}")

        return discount

    @classmethod
    def update_point_value(cls, new_value):
        """Cập nhật tỷ giá quy đổi điểm cho toàn hệ thống."""
        if not isinstance(new_value, int) or new_value <= 0:
            print("Tỷ giá mới không hợp lệ!")
            return False

        cls.point_value_vnd = new_value
        return True

    @staticmethod
    def is_valid_card_id(card_id):
        """Kiểm tra mã thẻ có dạng RC + 2 chữ số hay không."""
        if len(card_id) != 4:
            return False

        if not card_id.startswith("RC"):
            return False

        if not card_id[2:].isdigit():
            return False

        return True


def show_menu():
    print("\n===== HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE =====")
    print("1. Xem danh sách thẻ thành viên")
    print("2. Đăng ký thẻ mới")
    print("3. Khách mua hàng (Tích điểm)")
    print("4. Khách dùng điểm (Đổi ưu đãi)")
    print("5. Cập nhật tỷ giá quy đổi điểm (Hệ thống)")
    print("6. Thoát chương trình")
    print("======================================================")


def find_card_by_id(cards_database, card_id):
    for card in cards_database:
        if card.card_id == card_id:
            return card

    return None


def show_cards(cards_database):
    print("\n--- DANH SÁCH THẺ THÀNH VIÊN ---")

    if not cards_database:
        print("Chưa có thẻ thành viên nào trong hệ thống.")
        return

    for index, card in enumerate(cards_database, start=1):
        print(
            f"{index}. Mã: {card.card_id} | "
            f"Tên: {card.name:<20} | "
            f"Điểm: {card.points:<4} | "
            f"Hạng: {card.tier}"
        )


def register_card(cards_database):
    print("\n--- ĐĂNG KÝ THẺ THÀNH VIÊN MỚI ---")

    card_id = input("Nhập mã thẻ: ").strip()

    if not MemberCard.is_valid_card_id(card_id):
        print("Mã thẻ không hợp lệ!")
        print("Mã thẻ phải bắt đầu bằng RC và theo sau là 2 chữ số. Ví dụ: RC01")
        return

    if find_card_by_id(cards_database, card_id) is not None:
        print("Mã thẻ đã tồn tại trong hệ thống!")
        print("Vui lòng kiểm tra lại.")
        return

    name = input("Nhập tên khách hàng: ").strip()

    if name == "":
        print("Tên khách hàng không được để trống!")
        return

    new_card = MemberCard(card_id, name)
    cards_database.append(new_card)

    print("\nĐăng ký thẻ thành viên thành công!")
    print(f"Mã thẻ: {new_card.card_id}")
    print(f"Tên khách hàng: {new_card.name}")
    print(f"Điểm ban đầu: {new_card.points}")
    print(f"Hạng thẻ: {new_card.tier}")


def earn_points_flow(cards_database):
    print("\n--- KHÁCH MUA HÀNG - TÍCH ĐIỂM ---")

    card_id = input("Nhập mã thẻ: ").strip()
    card = find_card_by_id(cards_database, card_id)

    if card is None:
        print("Không tìm thấy mã thẻ trong hệ thống!")
        return

    try:
        bill_amount = int(input("Nhập tổng tiền hóa đơn: "))
    except ValueError:
        print("Tổng tiền hóa đơn phải là số nguyên!")
        return

    card.earn_points(bill_amount)


def redeem_points_flow(cards_database):
    print("\n--- KHÁCH DÙNG ĐIỂM - ĐỔI ƯU ĐÃI ---")
    print(f"Tỷ giá hiện tại: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")

    card_id = input("Nhập mã thẻ: ").strip()
    card = find_card_by_id(cards_database, card_id)

    if card is None:
        print("Không tìm thấy mã thẻ trong hệ thống!")
        return

    try:
        points_to_use = int(input("Nhập số điểm muốn sử dụng: "))
    except ValueError:
        print("Số điểm muốn sử dụng phải là số nguyên!")
        return

    card.redeem_points(points_to_use)


def update_point_value_flow():
    print("\n--- CẬP NHẬT TỶ GIÁ QUY ĐỔI ĐIỂM ---")
    print(f"Tỷ giá hiện tại: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")

    try:
        new_value = int(input("Nhập tỷ giá mới cho 1 điểm: "))
    except ValueError:
        print("Tỷ giá mới phải là số nguyên!")
        return

    if MemberCard.update_point_value(new_value):
        print("\nCập nhật tỷ giá thành công!")
        print(f"Tỷ giá mới: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")


def main():
    cards_database = [
        MemberCard("RC01", "Nguyen Van A", 150),
        MemberCard("RC02", "Tran Thi B", 20),
    ]

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        match choice:
            case "1":
                show_cards(cards_database)
            case "2":
                register_card(cards_database)
            case "3":
                earn_points_flow(cards_database)
            case "4":
                redeem_points_flow(cards_database)
            case "5":
                update_point_value_flow()
            case "6":
                print("Cảm ơn bạn đã sử dụng hệ thống thẻ thành viên Rikkei Coffee!")
                break
            case _:
                print("Chức năng không hợp lệ! Vui lòng chọn từ 1 đến 6.")


if __name__ == "__main__":
    main()