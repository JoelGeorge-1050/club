import config


class loancalculations:
    statement_month = ''
    
    def __init__(self,rows):
        self.name = rows["name"]
        self.loan_opening_balance = rows["loan_opening_balance"]
        self.statement_days = rows["statement_days"]
        self.new_loan =rows["new_loan"]
        self.no_of_days =rows["no_of_days"]
        self.repayment_cash =rows["repayment_cash"]
        self.repayment_online =rows["repayment_online"]
        
        self.loan_interest_rates = config.INTEREST_RATE
        self.loan_interest = self.interest_calculator()
        
        self.loan_total = self.loan_opening_balance + self.new_loan + self.loan_interest
        self.loan_closing_balance = self.loan_total - (self.repayment_cash + self.repayment_online)
        
        loancalculations.statement_month = rows["statement_month"]
        
        
    def interest_calculator(self):
        return round(
            self.loan_opening_balance*(config.INTEREST_RATE/100)*self.statement_days/365 +
            self.new_loan*(config.INTEREST_RATE/100)*self.no_of_days/365
            )
    
    def to_dict(self):
        return {
                "Name" : self.name,
                "Loan Opening Balance" : self.loan_opening_balance,
                "Current Number Of days" : self.statement_days,
                "New Loan" : self.new_loan,
                "No.Of Days" : self.no_of_days,
                "Interest Rates ":self.loan_interest_rates,
                "Interest":self.loan_interest,
                "Total":self.loan_total,
                "Repayment Cash" : self.repayment_cash,
                "Repayment Online" : self.repayment_online,
                "Closing Balance" : self.loan_closing_balance                
        }
        
        
class subscriptionCalculations:
    
    statement_month = ''
    
    def __init__(self,rows):
        self.name = rows["name"]
        self.opening_balance = rows["opening_balance"]
        self.subscription_online =rows["subscription_online"]
        self.subscription_cash =rows["subscription_cash"]
        self.fine_pending =rows["fine_pending"]
        self.fine_paid = rows["fine_paid"]
        self.current_account = rows["current_account"]
        
        self.total = self.opening_balance + self.subscription_cash + self.subscription_online
        subscriptionCalculations.statement_month = rows["statement_month"]
    def to_dict(self):
        
        return {
            "Name":self.name,
            "Opening Balance" : self.opening_balance,
            "Subscription Online": self.subscription_online,
            "Subscription Cash": self.subscription_cash,
            "Total":self.total,
            "Fine Pending":self.fine_pending,
            "Fine Paid": self.fine_paid,
            "Current Account":self.current_account
        }
    