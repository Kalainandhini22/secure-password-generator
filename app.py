from flask import Flask, render_template, request
import random
import string

app = Flask(__name__)

def generate_password(length, use_uppercase, use_lowercase, use_digits, use_symbols):
    # Word lists to make it more memorable
    words = ["Sun", "Tree", "Cloud", "Spiderman", "Fast", "Moon", "Duck", "Wind", "Star", "batman", "Fish", "Wave"]
    symbols_list = "!@#$%^&*"
    numbers = string.digits

    password = ""

    while len(password) < length:
        word = random.choice(words)
        if use_uppercase:
            word = word.capitalize()
        elif use_lowercase:
            word = word.lower()

        password += word

        if use_digits:
            password += random.choice(numbers)
        if use_symbols:
            password += random.choice(symbols_list)

    return password[:length]


@app.route('/', methods=['GET', 'POST'])
def index():
    password = ""
    if request.method == 'POST':
        length = int(request.form.get('length', 12))
        use_uppercase = 'uppercase' in request.form
        use_lowercase = 'lowercase' in request.form
        use_digits = 'digits' in request.form
        use_symbols = 'symbols' in request.form

        password = generate_password(length, use_uppercase, use_lowercase, use_digits, use_symbols)

    return render_template('index.html', password=password)

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)

