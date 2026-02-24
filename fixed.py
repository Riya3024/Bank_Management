class FixedAccount:
    interest = 0.07
    @staticmethod
    def maturity(balance, years):
        return balance * (1 + FixedAccount.interest * years)
