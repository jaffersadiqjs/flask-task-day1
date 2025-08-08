from flask import Flask, request, render_template, redirect, url_for

app = Flask(__name__)

logs = []

@app.route('/log-mood', methods=['GET', 'POST'])
def log_mood():
    if request.method == 'POST':
        mood_entry = {
            "name": request.form['name'],
            "mood": request.form['mood'],
            "reason": request.form['reason']
        }
        logs.append(mood_entry)
        return redirect(url_for('thank_you', name=mood_entry['name']))
    return render_template('log_mood.html')

@app.route('/mood-result')
def mood_result():
    return render_template('mood_result.html', logs=logs)

@app.route('/logs')
def filter_mood():
    mood = request.args.get('mood')
    filtered = [l for l in logs if l['mood'] == mood]
    return str(filtered)

@app.route('/thank-you/<name>')
def thank_you(name):
    return render_template('thank_you.html', name=name)

if __name__ == '__main__':
    app.run()
