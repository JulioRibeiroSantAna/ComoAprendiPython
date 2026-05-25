from flask import flash, render_template
from flask_login import login_user
from app import app, db
from app.models.tables import User, Post, Follow
from app.models.forms import LoginForm

@app.route('/index/<user>')
@app.route('/', defaults={'user': None})
def index(user):
    return render_template('index.html', user=user)

@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()

    if form.validate_on_submit():

        user = User.query.filter_by(username=form.username.data).first()
        if user and user.password == form.password.data:
            login_user(user, remember=form.remember_me.data)
            flash("Login realizado com sucesso!")
        else:
            flash("Credenciais inválidas!")
            new_user = User(
                form.username.data,
                form.password.data,
                "Nome Teste",
                f"{form.username.data}@email.com"
            )

            db.session.add(new_user)
            db.session.commit()

            flash("Usuário criado! Faça login novamente.")

    return render_template('login.html', form=form)

@app.route('/users')
@app.route('/users/<username>')
def r(username=None):

    if username:
        users = User.query.filter_by(username=username).all()
    else:
        users = User.query.all()

    return render_template('users.html', users=users)

@app.route('/users/update/<int:id>', methods=['GET','POST'])
def update_user(id):

    user = User.query.get(id)

    form = LoginForm()

    if form.validate_on_submit():

        user.username = form.username.data
        user.password = form.password.data

        db.session.commit()

        return "Usuário atualizado!"

    return render_template("login.html", form=form)

@app.route('/users/delete/<int:id>')
def delete_user(id):

    user = User.query.get(id)

    if user:
        db.session.delete(user)
        db.session.commit()
        return "Usuário deletado!"
    else:
        return "Usuário não encontrado"
