from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

stack = []  # our stack stored in memory

@app.route('/')
def index():
    return render_template('index.html', stack=stack)

@app.route('/push', methods=['POST'])
def push():
    value = request.form['value']
    stack.append(value)
    return redirect(url_for('index'))

@app.route('/pop')
def pop():
    if stack:
        stack.pop()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)