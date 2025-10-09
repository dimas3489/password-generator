from flask import Flask, render_template, request
import random
import string

app = Flask(__name__)


def generate_password(length, use_letters, use_digits):
    characters = ""
    if use_letters:
        characters += string.ascii_letters
    if use_digits:
        characters += string.digits

    if not characters:
        return "Не выбраны буквы или цифры для генерации пароля"

    return ''.join(random.choice(characters) for _ in range(length))


@app.route('/', methods=['GET', 'POST'])
def index():
    password = ""
    if request.method == 'POST':
        length = int(request.form['length'])
        use_letters = 'letters' in request.form
        use_digits = 'digits' in request.form

        password = generate_password(length, use_letters, use_digits)

    return render_template('index.html', password=password)


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=4000)