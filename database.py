import sqlite3
import os 
from club_entity import loans
import config

class clubDatabase:

    def __init__(self,db_path,db_name):
        self.db_name= db_name
        self.db_path = os.path.join(db_path,db_name)
        self.conn = None
        self.cursor = None
    #for flask
    
    
    def connect_db(self):
        self.conn = sqlite3.connect(self.db_path)
        self.cursor = self.conn.cursor()
        print(f"Database {self.db_name} connected successfully ")

    def create_table(self):
        
        self.cursor.execute(''' 
                    CREATE TABLE IF NOT EXISTS members(
                            member_id INTEGER  PRIMARY KEY AUTOINCREMENT, 
                            name TEXT NOT NULL UNIQUE
                            )
    
        ''')
        self.cursor.execute('''
                    CREATE TABLE IF NOT EXISTS statements(
                            statement_id INTEGER PRIMARY KEY AUTOINCREMENT,
                            statement_date TEXT UNIQUE,
                            statement_month TEXT NOT NULL,
                            statement_days INTEGER NOT NULL,
                            interest_rate REAL NOT NULL DEFAULT 12,
                            fine_amount INTEGER DEFAULT 10
                            )

         ''')
        self.cursor.execute(''' 
                    CREATE TABLE IF NOT EXISTS subscription(
                            subscription_id INTEGER PRIMARY KEY AUTOINCREMENT,
                            member_id INTEGER NOT NULL ,
                            statement_id INTEGER NOT NULL,

                            opening_balance REAL NOT NULL,
                            subscription_online REAL DEFAULT 0,
                            subscription_cash REAL DEFAULT 0,
                            fine_pending REAL DEFAULT 0,
                            fine_paid REAL DEFAULT 0,
                            current_account REAL DEFAULT 0,

                            FOREIGN KEY (statement_id) REFERENCES statements ON DELETE CASCADE,
                            FOREIGN KEY (member_id) REFERENCES members ON DELETE CASCADE
                            )
        
        ''')
        self.cursor.execute(''' 
                    CREATE TABLE IF NOT EXISTS loans(
                            loan_id INTEGER PRIMARY KEY AUTOINCREMENT,
                            statement_id INTEGER NOT NULL,
                            member_id INTEGER NOT NULL,

                            loan_opening_balance REAL DEFAULT 0,
                            new_loan REAL DEFAULT 0,
                            no_of_days INTEGER DEFAULT 0,
                            repayment_cash REAL DEFAULT 0,
                            repayment_online REAL DEFAULT 0,
                            FOREIGN KEY (statement_id) REFERENCES statements ON DELETE CASCADE,
                            FOREIGN KEY (member_id) REFERENCES members ON DELETE CASCADE
                            )

        ''')
        self.conn.commit()
        print("Tables created successfully")


    def close_db(self):
        self.conn.close()

    def initialize_db(self):
        self.connect_db()
        self.create_table()

    def insert_member_names(self,members_names):
        insert_query= "INSERT OR  IGNORE INTO members (name) VALUES (?)"
        self.cursor.executemany(insert_query,members_names)
        self.conn.commit()
        return self.cursor.rowcount

    def get_member_names(self):
        self.cursor.execute("""SELECT * FROM members""")
        members_data = self.cursor.fetchall()
        name_to_id = {name:id for id,name in members_data}
        id_to_name = {id: name for id,name in members_data}
        return  name_to_id,id_to_name
        
    def insert_statement(self,statement_data):
        insert_query = "INSERT OR IGNORE INTO statements (statement_date,statement_month,statement_days,interest_rate,fine_amount) VALUES (?,?,?,?,?)"
        self.cursor.execute(insert_query,statement_data)
        last_id = self.cursor.lastrowid
        self.conn.commit()
        return   last_id  


    def insert_loan(self,loan_data):
        loans_tupple = [
            (l_d.statement_id,l_d.member_id,l_d.loan_opening_balance,l_d.loan_new_loan,l_d.loan_no_of_days,l_d.loan_repayment_cash,l_d.loan_repayment_online) for l_d in loan_data
        ]
        insert_query = "INSERT INTO loans (statement_id,member_id,loan_opening_balance,new_loan,no_of_days,repayment_cash,repayment_online) VALUES (?,?,?,?,?,?,?)"
        self.cursor.executemany(insert_query,loans_tupple)
        self.conn.commit()

    def insert_subscription(self,subscription_data):
        subscription_tuple = [
            (i_d.member_id,i_d.statement_id,i_d.subscription_opening_balance,i_d.subscription_online,i_d.subscription_cash,i_d.subscription_fine_pending,i_d.subscription_fine_paid,i_d.subscription_current) for i_d in subscription_data
        ]
        insert_query = "INSERT INTO subscription (member_id,statement_id,opening_balance,subscription_online,subscription_cash,fine_pending,fine_paid,current_account) VALUES (?,?,?,?,?,?,?,?)"
        self.cursor.executemany(insert_query,subscription_tuple)
        self.conn.commit()

    def read_statement_data_id(self):
        self.cursor.execute("SELECT statement_id, statement_month FROM statements ORDER BY statement_date ASC")
        row = self.cursor.fetchall()
        print(row)
    
    def read_subscription_for_statement_id(self,statement_id= 10) :
        self.cursor.execute("SELECT * FROM subscription WHERE statement_id = ? ",(statement_id,) )
        subscription = self.cursor.fetchall()
        return subscription 
    
    def read_loan_from_statement_id(self,statement_id=3):
        self.cursor.execute("SELECT * FROM loans WHERE statement_id = ?",(statement_id,))
        loan = self.cursor.fetchall()
        return loan
        
    def read_loan_for_memeber_id(self,member_id):
        self.cursor.execute("SELECT * FROM loans WHERE member_id = ? ",(member_id))
        loan = self.cursor.fetchall()
        return loan
    
    
    
    #for the flask
    
            
if __name__ == "__main__":
    cwd_path = "D:/PROJECTS/Uniquez/code/"
    db_name ="club_database.db"
    cb = clubDatabase(cwd_path,db_name)
    cb.initialize_db()