from flask import Flask, render_template, url_for

app = Flask(__name__)


@app.route('/')
def resume():

    return render_template(
        'resume.html',
        page_title='Мoє Резюме',
        active_page='resume'
    )


@app.route('/contacts')
def contacts():

    return render_template(
        'contacts.html',
        page_title='Контакти',
        active_page='contacts'
    )

if __name__ == '__main__':

    app.run(debug=True)