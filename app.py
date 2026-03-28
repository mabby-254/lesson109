from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET'])
def index():
    result = None

    base = request.args.get('base')
    power = request.args.get('power')

    if base and power:
        base = float(base)
        power = float(power)
        result = base ** power

    return render_template('index.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)