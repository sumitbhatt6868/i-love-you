from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html', page='welcome')

@app.route('/sorry')
def sorry():
    return render_template('index.html', page='sorry')

@app.route('/thank-you')
def thank_you():
    return render_template('index.html', page='thankyou')

@app.route('/flower')
def flower():
    return render_template('index.html', page='flower')

if __name__ == '__main__':
    app.run(debug=True)