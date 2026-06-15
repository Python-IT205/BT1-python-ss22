import logging
logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.INFO,
    format="%(asctime)s - [%(levelname)s] - %(message)s"
)

def recharge(balance):
    try:
        amount = int(input("Nhập số tiền cần nạp: "))
        if amount <= 0:
            print("Số tiền nạp phải lớn hơn 0")
            return balance
        balance += amount
        logging.info(f"Deposit successful: +{amount} VND. Current Balance: {balance}")
        print("Nạp tiền thành công!")
        print(f"Số dư hiện tại: {balance} VND")
        return balance
    except ValueError as e:
        print("Vui lòng nhập số hợp lệ!")
        logging.error(f"ValueError: {e}")
        return balance

def transfer_money(balance):
    try:
        phone = input("Nhập số điện thoại người nhận: ").strip()
        if not phone.isdigit() or len(phone) != 10:
            raise ValueError("Số điện thoại phải gồm đúng 10 chữ số")

        amount = int(input("Nhập số tiền cần chuyển: "))
        if amount <= 0:
            raise ValueError("Số tiền phải lớn hơn 0")
        if amount > balance:
            raise ValueError("Số dư không đủ")

        if amount >= 10000000:
            logging.warning(f"High value transaction detected: {amount} VND to {phone}")

        balance -= amount
        logging.info(
            f"Transfer successful: {amount} VND to {phone}. Current Balance: {balance}"
        )
        print("Chuyển tiền thành công!")
        print(f"Số dư còn lại: {balance} VND")
        return balance
    except ValueError as e:
        logging.error(f"{type(e).__name__}: {e}")
        print(e)
        return balance


def input_money(balance):
    print(f"Số dư hiện tại: {balance} VND")
    logging.info(f"Số dư hiện tại trong tài khoản: {balance}")


def menu():
    print("========== VÍ MOMO GIẢ LẬP ==========")
    print("1. Nạp tiền vào ví")
    print("2. Chuyển tiền")
    print("3. Xem số dư hiện tại")
    print("4. Thoát chương trình")
    print("===============================================")


def main():
    balance = 0
    while True:
        menu()
        choice = input("Chọn chức năng (1-4): ")
        match choice:
            case "1":
                balance = recharge(balance)
            case "2":
                balance = transfer_money(balance)
            case "3":
                input_money(balance)
            case "4":
                print("Kết thúc chương trình.")
                break
            case _:
                print("Lựa chọn không hợp lệ")


if __name__ == "__main__":
    main()
