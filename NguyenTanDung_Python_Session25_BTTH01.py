class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, account_number, account_name):
        self.account_number = account_number
        self.__balance = 0
        self._account_name = account_name.strip().upper()

    # @property: biến balance thành thuộc tính chỉ đọc từ bên ngoài,
    # không có setter nên không thể gán trực tiếp (vd: acc.balance = 999 sẽ báo lỗi)
    @property
    def balance(self):
        return self.__balance

    # @property: cho phép đọc account_name như thuộc tính thông thường
    @property
    def account_name(self):
        return self._account_name

    # @account_name.setter: kích hoạt khi gán acc.account_name = "...",
    # tự động xử lý dữ liệu (strip + upper) trước khi lưu vào _account_name
    @account_name.setter
    def account_name(self, new_name):
        cleaned = new_name.strip()
        if not cleaned:
            print("Tên tài khoản không được để trống")
            return
        self._account_name = cleaned.upper()

    # @staticmethod: không nhận self hay cls, chỉ xử lý dữ liệu đầu vào thuần túy,
    # không cần truy cập bất kỳ thuộc tính nào của class hay instance
    @staticmethod
    def validate_account_number(account_number):
        return account_number.isdigit() and len(account_number) == 10

    # @classmethod: nhận cls thay vì self, dùng để sửa class attribute transaction_fee,
    # thay đổi này áp dụng cho toàn bộ các đối tượng BankAccount trong hệ thống
    @classmethod
    def update_transaction_fee(cls, new_fee):
        cls.transaction_fee = new_fee

    def deposit(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return
        self.__balance += amount
        print(f"Nạp tiền thành công: +{amount:,.0f} VND")
        print(f"Số dư mới: {self.__balance:,.0f} VND")

    def withdraw(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return
        total = amount + BankAccount.transaction_fee
        if self.__balance < total:
            print("Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch")
            print(f"Số dư mới: {self.__balance:,.0f} VND")
            return
        self.__balance -= total
        print(f"Rút tiền thành công: -{amount:,.0f} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,.0f} VND")
        print(f"Số dư mới: {self.__balance:,.0f} VND")

    def display_info(self):
        print(f"Ngân hàng: {BankAccount.bank_name}")
        print(f"Số tài khoản: {self.account_number}")
        print(f"Tên chủ tài khoản: {self._account_name}")
        print(f"Số dư hiện tại: {self.__balance:,.0f} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,.0f} VND")


def open_account():
    print("--- MỞ TÀI KHOẢN MỚI ---")
    while True:
        account_number = input("Nhập số tài khoản 10 chữ số: ")
        if BankAccount.validate_account_number(account_number):
            break
        print("Số tài khoản không hợp lệ!")
        print("Số tài khoản phải gồm đúng 10 chữ số.")

    account_name = input("Nhập tên chủ tài khoản: ")
    account = BankAccount(account_number, account_name)
    print("Mở tài khoản thành công!")
    print(f"Số tài khoản: {account.account_number}")
    print(f"Tên chủ tài khoản: {account.account_name}")
    return account


def view_account(current_account):
    print("--- THÔNG TIN TÀI KHOẢN ---")
    if current_account is None:
        print("Hệ thống chưa có thông tin tài khoản")
        print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
        return
    current_account.display_info()


def transaction(current_account):
    print("--- GIAO DỊCH NẠP / RÚT TIỀN ---")
    if current_account is None:
        print("Hệ thống chưa có thông tin tài khoản")
        print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
        return

    print("1. Nạp tiền")
    print("2. Rút tiền")
    choice = input("Chọn loại giao dịch (1-2): ").strip()

    if choice not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return

    try:
        amount = float(input("Nhập số tiền giao dịch: "))
    except ValueError:
        print("Số tiền không hợp lệ.")
        return

    if choice == "1":
        current_account.deposit(amount)
    else:
        current_account.withdraw(amount)


def update_account_name(current_account):
    print("--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")
    if current_account is None:
        print("Hệ thống chưa có thông tin tài khoản")
        print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
        return

    new_name = input("Nhập tên mới: ")
    old_name = current_account.account_name
    current_account.account_name = new_name
    if current_account.account_name != old_name:
        print(f"Cập nhật thành công. Tên mới: {current_account.account_name}")


def update_system_fee():
    print("--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")
    print(f"Phí giao dịch hiện tại: {BankAccount.transaction_fee:,.0f} VND")

    try:
        new_fee = float(input("Nhập phí giao dịch mới: "))
    except ValueError:
        print("Phí giao dịch không hợp lệ.")
        return

    if new_fee < 0:
        print("Phí giao dịch không được âm")
        print(f"Phí giao dịch hiện tại vẫn là {BankAccount.transaction_fee:,.0f} VND")
        return

    BankAccount.update_transaction_fee(new_fee)
    print(f"Đã cập nhật phí giao dịch toàn hệ thống thành {BankAccount.transaction_fee:,.0f} VND")


def print_menu():
    print("\n===== VIETCOMBANK DIGIBANK SIMULATOR =====")
    print("1. Mở tài khoản mới")
    print("2. Xem thông tin tài khoản")
    print("3. Giao dịch Nạp / Rút tiền")
    print("4. Cập nhật Tên chủ tài khoản")
    print("5. Đổi phí giao dịch hệ thống")
    print("6. Thoát chương trình")
    print("==========================================")


def main():
    current_account = None

    while True:
        print_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            current_account = open_account()
        elif choice == "2":
            view_account(current_account)
        elif choice == "3":
            transaction(current_account)
        elif choice == "4":
            update_account_name(current_account)
        elif choice == "5":
            update_system_fee()
        elif choice == "6":
            print("Cảm ơn bạn đã sử dụng Vietcombank Digibank!")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 6.")


if __name__ == "__main__":
    main()