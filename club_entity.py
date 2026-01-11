import config

class members :
    def __init__(self, name_to_id):
        self.name_to_id = name_to_id
    
    def check(self):
        for name,id in self.name_to_id.items():
            print(f"the name is {name} \n the id is {id}")

class statements:
    def __init__(self,statements_data):
        self.statement_id = statements_data.get("statement_id", 0)
        self.statement_date = statements_data.get("statement_date", "")
        self.statement_month = statements_data.get("statement_month", "")
        self.statement_days = statements_data.get("statement_days", 0.0)
        self.statement_interest_rate = statements_data.get("interest_rate", config.INTEREST_RATE)
        self.statement_fine_amount = statements_data.get("fine_amount", config.FINE_AMOUNT)

    def get_statment_data(self):
        print(self.statement_date,self.statement_month,self.statement_days,self.statement_interest_rate,self.statement_fine_amount)
    
    def get_statement_data_for_database(self):
        data = (self.statement_date,self.statement_month,self.statement_days,self.statement_interest_rate,self.statement_fine_amount)
           
        

        return data

class subscription:
    def __init__(self,subscription_data):
        self.subscription_id = 0
        self.member_id = subscription_data.get("member_id",-1)
        self.statement_id = subscription_data.get("statement_id",-1)

        self.subscription_name = subscription_data.get("subscription_name"," ")
        self.subscription_opening_balance = subscription_data.get("opening_balance",0)
        self.subscription_cash = subscription_data.get("subscription_cash",0)
        self.subscription_online = subscription_data.get("subscription_online",0)
        self.subscription_total = subscription_data.get("subscription_total",0)
        self.subscription_fine_pending =subscription_data.get("fine_pending",0)
        self.subscription_fine_paid=subscription_data.get("fine_paid",0)
        self.subscription_fine_new= 0 #if self.subscription_cash + self.subscription_online > 0 else 0 
        self.subscription_fine_balance =subscription_data.get("fine_balance",0)
        self.subscription_current = subscription_data.get("current_account",0)
    
    def populate_subscription(self):
        self.subscription_total = self.subscription_opening_balance +self.subscription_cash + self.subscription_online
        self.subscription_fine_new = 0 if self.subscription_cash + self.subscription_online > 0 else 10
        self.subscription_fine_balance = (self.subscription_fine_pending + self.subscription_fine_new) - self.subscription_fine_paid

    def print_subscription_values(self):
        print(f"subscription_id: {self.subscription_id}")
        print(f"member_id: {self.member_id}")
        print(f"statement_id: {self.statement_id}")

        print(f"subscription_name: {self.subscription_name}")
        print(f"subscription_opening_balance: {self.subscription_opening_balance}")
        print(f"subscription_cash: {self.subscription_cash}")
        print(f"subscription_online: {self.subscription_online}")
        print(f"subscription_total: {self.subscription_total}")

        print(f"subscription_fine_pending: {self.subscription_fine_pending}")
        print(f"subscription_fine_paid: {self.subscription_fine_paid}")
        print(f"subscription_fine_new: {self.subscription_fine_new}")
        print(f"subscription_fine_balance: {self.subscription_fine_balance}")

        print(f"subscription_current: {self.subscription_current}")

class loans:
    statement_id = None
    
    def __init__(self,loan_data):
       self.loan_id = loan_data.get("loan_id",-1)
       self.member_id = loan_data.get("member_id",-1)
       self.statement_id = loan_data.get("statement_id",-1)
       self.loan_name = loan_data.get("loan_name",'')
       self.loan_opening_balance = loan_data.get("loan_opening_balance",-1)
       self.loan_no_of_existing_days =loan_data.get("loan_no_of_existing_days",-1)
       self.loan_new_loan = loan_data.get("loan_new_loan",0)
       self.loan_no_of_days =loan_data.get("loan_no_of_days",0)
       
       self.loan_interest_rates =loan_data.get("loan_interest_rates",0)
       self.loan_interest_money =loan_data.get("loan_interest_money",0)
       self.loan_total =loan_data.get("loan_total",0)
       
       self.loan_repayment_cash =loan_data.get("loan_repayment_cash",0)
       self.loan_repayment_online =loan_data.get("loan_repayment_online",0)
       self.loan_closing_balance = loan_data.get("loan_closing_balance",0)

    def get_loan_data(self):
        print(self)

    def populate_loan_data(self,loan_data,statement_obj):
        self.loan_id = 0
        #TODO the memeber id and loan name 
        self.member_id= loan_data.get("member_id")
        self.statement_id = loan_data.get("statement_id")
        self.loan_no_of_existing_days = statement_obj.statement_days 
        self.loan_interest_rates = config.INTEREST_RATE
        self.loan_interest_money = self.interest_calculator()
        self.loan_total = self.loan_opening_balance + self.loan_new_loan + self.loan_interest_money
        self.loan_closing_balance = self.loan_total - (self.loan_repayment_cash + self.loan_repayment_online)
    
    def interest_calculator(self):
        return round(
            self.loan_opening_balance*(config.INTEREST_RATE/100)*self.loan_no_of_existing_days/365 +
            self.loan_new_loan*(config.INTEREST_RATE/100)*self.loan_no_of_days/365
            )
    
    def print_loan_details(self):
        rows = [
            ("Loan ID", self.loan_id),
            ("Member ID", self.member_id),
            ("Statement ID",self.statement_id),
            ("Loan Name", self.loan_name),
            ("Opening Balance", self.loan_opening_balance),
            ("Existing Days", self.loan_no_of_existing_days),
            ("New Loan Amount", self.loan_new_loan),
            ("New Loan Days", self.loan_no_of_days),
            ("Interest Rate (%)", self.loan_interest_rates),
            ("Interest Amount", self.loan_interest_money),
            ("Loan Total", self.loan_total),
            ("Repayment (Cash)", self.loan_repayment_cash),
            ("Repayment (Online)", self.loan_repayment_online),
            ("Closing Balance", self.loan_closing_balance),
        ]

        col1_width = max(len(label) for label, _ in rows)
        col2_width = max(len(str(value)) for _, value in rows)

        print("-" * (col1_width + col2_width + 7))
        print(f"| {'Field'.ljust(col1_width)} | {'Value'.ljust(col2_width)} |")
        print("-" * (col1_width + col2_width + 7))

        for label, value in rows:
            print(f"| {label.ljust(col1_width)} | {str(value).ljust(col2_width)} |")

        print("-" * (col1_width + col2_width + 7))
    
    #for flask
    
    def get_usable_loan(self, loan_data):
        pass