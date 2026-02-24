class SavingAccount:
    interest = 0.04
    @staticmethod
    def interest_amount(balance):
        return balance * SavingAccount.interest
