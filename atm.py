DAILY_DEPOSIT_LIMIT = 2000.00
DAILY_WITHDRAWAL_LIMIT = 1000.00


def view_account_info(current_user):
    print("--- Account Information ---")
    print(f"Account Holder: {current_user['username']}")
    print(f"Account Number: {current_user['account_number']}")
    print(f"Available Balance: {current_user['balance']:.2f} AZN")
    print(f"Account Status: {current_user['status']}")


def deposit_money(current_user, atm_data):
    try:
        amount = float(input("Enter amount to deposit (AZN): "))
    except ValueError:
        print("Invalid input. Please enter a valid number.")
        return

    if amount <= 0:
        print("Deposit declined: amount must be positive.")
        return

    if current_user.get('deposit_used', 0.0) + amount > DAILY_DEPOSIT_LIMIT:
        print("Deposit declined: daily deposit limit exceeded.")
        return

    current_user['balance'] += amount
    current_user['deposit_used'] = current_user.get('deposit_used', 0.0) + amount
    atm_data['cash_reserve'] += amount

    print(f"Deposited successfully: {amount:.2f} AZN")
    print(f"New balance: {current_user['balance']:.2f} AZN")


def withdraw_money(current_user, atm_data):
    try:
        amount = float(input("Enter amount to withdraw (AZN): "))
    except ValueError:
        print("Invalid input. Please enter a valid number.")
        return

    if amount <= 0:
        print("Withdrawal declined: amount must be positive.")
        return

    if amount > atm_data['cash_reserve']:
        print("Withdrawal declined: ATM has insufficient cash.")
        return

    if current_user.get('withdrawal_used', 0.0) + amount > DAILY_WITHDRAWAL_LIMIT:
        print("Withdrawal declined: daily withdrawal limit exceeded.")
        return

    commission = 0.0
    if amount > 500:
        commission = (amount - 500) * 0.02

    total_deduction = amount + commission
    if total_deduction > current_user['balance']:
        print("Withdrawal declined: Insufficient balance.")
        return

    current_user['balance'] -= total_deduction
    current_user['withdrawal_used'] = current_user.get('withdrawal_used', 0.0) + amount
    atm_data['cash_reserve'] -= amount

    print(f"Withdrawal successful: {amount:.2f} AZN")
    if commission > 0:
        print(f"Commission applied: {commission:.2f} AZN")
    print(f"New balance: {current_user['balance']:.2f} AZN")


def show_daily_limits(current_user):
    print("--- Daily Limits ---")
    deposit_used = current_user.get('deposit_used', 0.0)
    print(f"Deposit Used Today: {deposit_used:.2f} AZN (Limit: {DAILY_DEPOSIT_LIMIT:.2f} AZN)")
    print(f"Remaining Deposit Limit: {DAILY_DEPOSIT_LIMIT - deposit_used:.2f} AZN")

    print("-" * 25)
    withdrawal_used = current_user.get('withdrawal_used', 0.0)
    print(f"Withdrawal Used Today: {withdrawal_used:.2f} AZN (Limit: {DAILY_WITHDRAWAL_LIMIT:.2f} AZN)")
    print(f"Remaining Withdrawal Limit: {DAILY_WITHDRAWAL_LIMIT - withdrawal_used:.2f} AZN")


if __name__ == "__main__":
    current_user = {
        'username': 'Test User',
        'account_number': 'AZ0001',
        'balance': 1500.00,
        'status': 'Active',
    }
    atm_data = {'cash_reserve': 10000.00}

    while True:
        print("\n1. Hesab məlumatı")
        print("2. Pul yatır")
        print("3. Pul çıxar")
        print("4. Gündəlik limitlər")
        print("0. Çıxış")
        choice = input("Seçim: ")

        if choice == "1":
            view_account_info(current_user)
        elif choice == "2":
            deposit_money(current_user, atm_data)
        elif choice == "3":
            withdraw_money(current_user, atm_data)
        elif choice == "4":
            show_daily_limits(current_user)
        elif choice == "0":
            break
        else:
            print("Yanlış seçim.")