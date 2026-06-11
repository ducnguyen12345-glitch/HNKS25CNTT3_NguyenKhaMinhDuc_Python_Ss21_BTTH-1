
import logging


logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class InvalidAmountError(Exception):
    pass


class InsufficientBalanceError(Exception):
    pass


class Wallet:
    def __init__(self):
        self.balance = 0

    def deposit(self, amount):
        if amount <= 0:
            raise InvalidAmountError

        self.balance += amount

        logging.info(f"Deposit successful: +{amount} VND. Current Balance: {self.balance}")

    def transfer(self, phone, amount):
        if amount <= 0:
            raise InvalidAmountError

        if amount > self.balance:
            raise InsufficientBalanceError

        if amount >= 10000000:
            logging.warning(f"High value transaction detected: {amount} VND to {phone}")

        self.balance -= amount

        logging.info(f"Transfer successful: -{amount} VND to {phone}. Current Balance: {self.balance}")


def deposit_money(wallet):
    print("\n--- NẠP TIỀN VÀO VÍ ---")

    while True:
        try:
            amount = float(input("Nhập số tiền cần nạp: "))
            wallet.deposit(amount)

            print(f"\nNạp tiền thành công: +{amount:,.0f} VND")
            print(f"Số dư hiện tại: {wallet.balance:,.0f} VND")
            break

        except ValueError:
            print("Lỗi: Vui lòng nhập số tiền hợp lệ.")
            logging.error("ValueError: Invalid numeric input for deposit.")

        except InvalidAmountError:
            print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")
            logging.error(f"InvalidAmountError: Attempted to process {amount} VND.")
            break


def transfer_money(wallet):
    print("\n--- CHUYỂN TIỀN ---")

    phone = input("Nhập số điện thoại người nhận: ").strip()

    if not phone.isdigit() or len(phone) != 10:
        print("Số điện thoại không hợp lệ.")
        return

    try:
        amount = float(input("Nhập số tiền cần chuyển: "))
        wallet.transfer(phone, amount)

        print(f"\nChuyển tiền thành công tới số điện thoại {phone}.")
        print(f"Số tiền đã chuyển: {amount:,.0f} VND")
        print(f"Số dư còn lại: {wallet.balance:,.0f} VND")

    except ValueError:
        print("Lỗi: Vui lòng nhập số tiền hợp lệ.")
        logging.error("ValueError: Invalid numeric input for transfer.")

    except InvalidAmountError:
        print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")
        logging.error(
            f"InvalidAmountError: Attempted to process {amount} VND."
        )

    except InsufficientBalanceError:
        print("Giao dịch thất bại: Số dư của bạn không đủ.")
        print(f"Số dư hiện tại: {wallet.balance:,.0f} VND")

        logging.error(
            f"InsufficientBalanceError: Attempted to transfer {amount} VND "
            f"with balance {wallet.balance} VND."
        )


def read_logs():
    print("\n--- 5 SỰ KIỆN GẦN NHẤT TRONG HỆ THỐNG ---")

    try:
        with open("momo_transactions.log", "r", encoding="utf-8") as file:
            logs = file.readlines()

        if not logs:
            print("Chưa có lịch sử giao dịch nào trong hệ thống.")
            return

        for index, log in enumerate(logs[-5:], start=1):
            print(f"{index}. {log.strip()}")

    except FileNotFoundError:
        print("Chưa có lịch sử giao dịch nào trong hệ thống.")


def show_balance(wallet):
    print("\n--- SỐ DƯ VÍ MOMO ---")
    print(f"Số dư hiện tại: {wallet.balance:,.0f} VND")

    logging.info(f"Balance checked. Current Balance: {wallet.balance}")


def display_menu():
    print("\n========== VÍ MOMO GIẢ LẬP ==========")
    print("1. Nạp tiền vào ví")
    print("2. Chuyển tiền")
    print("3. Xem lịch sử hệ thống")
    print("4. Xem số dư tài khoản")
    print("5. Thoát chương trình")
    print("=====================================")


def main():
    wallet = Wallet()

    while True:
        display_menu()

        try:
            choice = int(input("Chọn chức năng (1-5): "))

        except ValueError:
            print("Vui lòng nhập số từ 1 đến 5.")
            continue

        if choice == 1:
            deposit_money(wallet)

        elif choice == 2:
            transfer_money(wallet)

        elif choice == 3:
            read_logs()

        elif choice == 4:
            show_balance(wallet)

        elif choice == 5:
            print("Cảm ơn bạn đã sử dụng dịch vụ.")
            logging.info("System shutdown")
            break

        else:
            print("Chức năng không hợp lệ.")


if __name__ == "__main__":
    main()

