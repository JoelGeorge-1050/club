from flask import Flask,render_template,redirect,request,url_for,abort
from database_model import databaseModel
import config 
from models import loancalculations,subscriptionCalculations
from datetime import datetime, date
from calendar import monthrange

app = Flask(__name__)
db = databaseModel()

@app.route('/')
def home():
    with db.get_db() as conn:
        cursor = conn.cursor()
        data = cursor.execute('''SELECT * FROM members''').fetchall()
    return render_template('index.html', members=data)


@app.route('/statements')
def statements():
    rows = db.get_statement_data_id_flask()
    return render_template('statements.html',statements=rows)

@app.route('/statements/details/<int:statement_id>')
def statement_details(statement_id):
    return render_template('statement_details.html',statement_id = statement_id)

@app.route('/statements/details/<int:statement_id>/loan')
def loan_details(statement_id):
    rows = db.get_loan_data(statement_id)
    loans = [ loancalculations(row).to_dict() for row in rows ]
    
    return render_template('loans_for_statement.html',loans=loans,month = loancalculations.statement_month)

@app.route('/statements/details/<int:statement_id>/subscription')
def subscription_details(statement_id):
    rows = db.get_subscription_data(statement_id)
    subs = [subscriptionCalculations(row).to_dict() for row in rows]
    return render_template('subscription_details.html' ,subs = subs,month = subscriptionCalculations.statement_month)

@app.route("/statements/new",methods=['GET','POST'])
def new_statement():
    next_month = db.get_next_month_for_statement()
    no_of_days = monthrange(next_month.year,next_month.month)[1]
    month_end = next_month.replace(day = no_of_days)
    
    if request.method == 'POST' :
        selected_date = datetime.strptime(request.form["new_statement"],"%Y-%m-%d").date() 
        if not (next_month <= selected_date <= month_end):
            abort(400,"Invalid statement date")
            
        
        return redirect("/")
    
    
    return render_template('new_statement.html', 
                           month_label = next_month.strftime("%B %Y"),
                           min_date = next_month.isoformat(),
                           max_date = month_end.isoformat(),)
    

if __name__ == '__main__':
        
    app.run(debug=True)