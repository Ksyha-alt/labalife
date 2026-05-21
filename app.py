from flask import Flask, render_template, request
import game_of_life

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/live')
def live():
    step = int(request.args.get('step', 0))
    if step == 0:
        grid = game_of_life.random_grid(20, 20)
    else:
        grid = game_of_life.random_grid(20, 20)
    return render_template('live.html', grid=grid, step=step)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)  