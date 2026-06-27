class Account:
    def __init__(self, acc_no=0, name='', acc_type='', deposit=0.0):
        self.acc_no = acc_no
        self.name = name
        self.acc_type = acc_type
        self.deposit = deposit

    def show(self):
        print(f"Account Number  : {self.acc_no}")
        print(f"Holder Name     : {self.name}")
        print(f"Account Type    : {self.acc_type}")
        print(f"Balance         : {self.deposit:.2f}")

    def report(self):
        print(f"{self.acc_no:<15}{self.name:<25}{self.acc_type:<10}{self.deposit:.2f}")