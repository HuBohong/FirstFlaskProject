from flask import Flask

app = Flask(__name__)


@app.route('/')
def hello_world():
    """ initial greeting message"""
    # put application's code here
    return '<h1>Hello World :)</h1>'


@app.route('/greet')
@app.route('/greet/<name>')
def greet(name=""):
    """initial print hello with name"""
    return f"Hello {name}"


@app.route('/ctof/<celsius>')
def ctof(celsius=0):
    """route for convert Celsius to Fahrenheit"""
    fahrenheit = convert_celsius_to_fahrenheit(celsius)
    return f"The temperature is {fahrenheit}"


def convert_celsius_to_fahrenheit(celsius: float) -> float:
    """Convert Celsius to Fahrenheit"""
    fahrenheit = float(celsius) * 9.0 / 5 + 32
    return fahrenheit


if __name__ == '__main__':
    app.run()
