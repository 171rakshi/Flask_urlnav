from flask import Flask,render_template

FAI=Flask(__name__)

@FAI.route('/sfiles')
def sfiles():
    return render_template('sfiles.html')

@FAI.route('/new')
def new():
    return render_template('new.html')

if __name__=='__main__':
    FAI.run(debug=True)
