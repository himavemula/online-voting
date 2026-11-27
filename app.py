from flask import Flask, render_template, request, redirect
from db_config import db
from models import Vote

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:%40Preethi33@localhost/voting_db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/vote', methods=['POST'])
def vote():
    selected_option = request.form['option']
    new_vote = Vote(option=selected_option)
    db.session.add(new_vote)
    db.session.commit()
    return redirect('/results')

@app.route('/results')
def results():
    votes = Vote.query.all()

    count = {}
    for vote in votes:
        count[vote.option] = count.get(vote.option, 0) + 1

    return render_template('results.html', results=count)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)