from apps.app import db
from apps.auth.forms import SignupForm, LoginForm
from apps.crud.models import User
from flask import Blueprint, render_template, flash, redirect, url_for, request
from flask_login import login_user, logout_user, login_required


auth = Blueprint(
    "auth",
    __name__,
    template_folder="templates",
    static_folder="static",
)

# index 엔드포인트를 작성한다.
@auth.route("/")
def index():
    return render_template("auth/index.html")

@auth.route("/signup", methods=["GET", "POST"])
def signup():
    form = SignupForm()
    if form.validate_on_submit():
        user = User(
            username=form.username.data,
            email=form.email.data,
            password=form.password.data,
        )

        # 이메일 주소 중복 체크
        if user.is_duplicate_email():
            flash("이 이메일 주소는 이미 등록되어 있습니다.")
            return redirect(url_for("auth.signup"))
        
        # 사용자 정보를 등록한다
        db.session.add(user)
        db.session.commit()
        # 사용자 정보를 세션에 저장한다
        login_user(user)
        # GET 파라미터에 next 키가 존재하고, 값이 없는 경우 사용자 일람 페이지로 리다이렉트
        next_ = request.args.get("next")
        if next_ is None or not next_.startswith("/"):
            next_ = url_for("crud.users")
        return redirect(next_)
    
    return render_template("auth/signup.html", form=form)

@auth.route("/login", methods=["GET", "POST"])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        # 이메일 주소로 데이터베이스에 사용자가 있는지 검사한다.
        user = User.query.filter_by(email=form.email.data).first()

        # 사용자가 존재하고 비밀번호가 일치하면 로그인을 허가한다.
        if user and user.verify_password(form.password.data):
            login_user(user)
            next_ = request.args.get("next")
            if next_ is None or not next_.startswith("/"):
                next_ = url_for("crud.users")
            return redirect(next_)
        
        # 로그인 실패 메시지를 설정한다.
        flash("이메일 주소 또는 비밀번호가 올바르지 않습니다.")
    return render_template("auth/login.html", form=form)

@auth.route("/logout")
def logout():
    logout_user()
    return redirect(url_for("auth.index"))
    