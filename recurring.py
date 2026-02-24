class RecurringAccount:
    interest = 0.06
    @staticmethod
    def maturity(monthly, months):
        return monthly * months * (1 + RecurringAccount.interest)
