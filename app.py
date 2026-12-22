from flask import Flask, render_template

app = Flask(__name__)

# Dynamic information passed to the HTML templates
highlights = [
    {"title": "Modern Equipment", "description": "Train with quality strength and cardio equipment."},
    {"title": "Expert Trainers", "description": "Get guidance to improve your fitness safely."},
    {"title": "Flexible Timings", "description": "Choose a workout time that suits your routine."}
]

plans = [
    {"name": "Basic", "price": "Rs. 2,000", "period": "/ month", "features": ["Gym access", "Locker facility", "Basic workout guidance"]},
    {"name": "Standard", "price": "Rs. 3,500", "period": "/ month", "features": ["All Basic benefits", "Trainer guidance", "Group fitness sessions"]},
    {"name": "Premium", "price": "Rs. 5,000", "period": "/ month", "features": ["All Standard benefits", "Personal training", "Customized fitness plan"]}
]

@app.route('/')
def home():
    return render_template('index.html', highlights=highlights)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/membership')
def membership():
    return render_template('membership.html', plans=plans)

if __name__ == '__main__':
    app.run(debug=True)
