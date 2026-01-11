import sqlite3
import os
import config
from datetime import datetime, date
from calendar import monthrange
from dateutil.relativedelta import relativedelta

class databaseModel:
    
    def get_db(self):
        with sqlite3.connect(os.path.join(config.DB_PATH,config.DB_NAME)) as conn:
            conn.row_factory = sqlite3.Row
            return conn
    
    def get_statement_data_id_flask(self):
        with sqlite3.connect(os.path.join(config.DB_PATH,config.DB_NAME)) as conn:
            conn.row_factory = sqlite3.Row
            return conn.execute("SELECT statement_id, statement_month FROM statements ORDER BY statement_date ASC").fetchall()
    
    def get_loan_data(self,statement_id):
        with sqlite3.connect(os.path.join(config.DB_PATH,config.DB_NAME)) as conn:
            conn.row_factory = sqlite3.Row
            return conn.execute('''
                                SELECT members.name,
                                statements.statement_month,
                                loans.loan_opening_balance,
                                statements.statement_days,
                                loans.new_loan,
                                loans.no_of_days,
                                loans.repayment_cash,
                                loans.repayment_online
                                FROM loans 
                                JOIN members ON members.member_id = loans.member_id
                                JOIN statements ON statements.statement_id = loans.statement_id
                                WHERE loans.statement_id = ?''',(statement_id,)).fetchall()
            
    def get_subscription_data(self,statement_id):
        with sqlite3.connect(os.path.join(config.DB_PATH,config.DB_NAME)) as conn:
            conn.row_factory = sqlite3.Row
            return conn.execute(""" 
                         SELECT members.name,
                         statements.statement_month,
                         subscription.opening_balance,
                         subscription.subscription_online,
                         subscription.subscription_cash,
                         subscription.fine_pending,
                         subscription.fine_paid,
                         subscription.current_account
                         from subscription
                         JOIN members ON members.member_id = subscription.member_id
                         JOIN statements ON statements.statement_id = subscription.statement_id
                         WHERE subscription.statement_id = ?                   
                         """,(statement_id,)).fetchall()
            
    def get_next_month_for_statement(self):
        conn = self.get_db()
        
        row = conn.execute(''' 
                    SELECT statement_date
                    FROM statements 
                    ORDER BY statement_date DESC
                    ''').fetchone()
        if not row :  
            return date.today().replace(day=1)
           
        last_month= datetime.strptime(row["statement_date"],"%Y-%m-%d").date().replace(day=1)
        next_month = last_month + relativedelta(months=1) 
        return next_month
        
if __name__ == '__main__':
    
    test = databaseModel()
    test.get_next_month_for_statement()
        
        