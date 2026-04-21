from apps.crud.forms import UserForm
from flask import Blueprint, render_template, redirect, url_for, flash
from apps.app import db
from apps.crud.models import User
from sqlalchemy.exc import IntegrityError
from flask_login import login_required

# crud 블루프린트
crud = Blueprint("crud", __name__, template_folder="templates", static_folder="static")

# auth 블루프린트  
auth = Blueprint("auth", __name__, template_folder="templates", static_folder="static")

# ===== AUTH ROUTES =====
@auth.route("/")
def auth_index():
    return render_template("index.html")

# ===== CRUD ROUTES =====
@crud.route("/")
@login_required
def index():
    return render_template("index.html")

@crud.route("/sql")
@login_required
def sql():
    db.session.query(User).first()
    return "콘솔 로그를 확인해 주세요."

@crud.route("/user/new", methods=["GET", "POST"])
@login_required
def create_user():
    form = UserForm()
    if form.validate_on_submit():
        user = User(
            username=form.username.data,
            email=form.email.data,
            password=form.password.data,    
        )
        try:
            db.session.add(user)
            db.session.commit()
            return redirect(url_for("crud.users"))
        except IntegrityError:
            db.session.rollback()
            flash("이 이메일은 이미 등록되어 있습니다.", "error")
    return render_template("create_user.html", form=form)

@crud.route("/users")
@login_required
def users():
    users = User.query.all()
    return render_template("index.html", users=users)

@crud.route("/user/<user_id>", methods=["GET", "POST"])
@login_required
def edit_user(user_id):
    form = UserForm()
    user = User.query.filter_by(id=user_id).first()
    if form.validate_on_submit():
        user.username = form.username.data
        user.email = form.email.data
        user.password = form.password.data
        db.session.add(user)
        db.session.commit()
        return redirect(url_for("crud.users"))
    return render_template("edit.html", form=form, user=user)

@crud.route("/user/<user_id>/delete", methods=["POST"])
@login_required
def delete_user(user_id):
    user = User.query.filter_by(id=user_id).first()
    if user:
        db.session.delete(user)
        db.session.commit()
    return redirect(url_for("crud.users"))
