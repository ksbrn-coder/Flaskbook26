from pathlib import Path
from flask import Flask
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from flask_wtf.csrf import CSRFProtect
from flask_login import LoginManager

db = SQLAlchemy()
csrf = CSRFProtect()
login_manager = LoginManager()
login_manager.login_view = "auth.login"
login_manager.login_message = ""


def create_app(config_key="local"):
    app = Flask(__name__)
    app.config.from_mapping(
        SECRET_KEY="02320940909ssf",
        SQLALCHEMY_DATABASE_URI=f"sqlite:///{Path(__file__).parent.parent / 'local.sqlite'}",
        SQLALCHEMY_TRACK_MODIFICATIONS=False,
        SQLALCHEMY_ECHO=True,
        WTF_CSRF_SECRET_KEY="03091AFG944"
    )

    csrf.init_app(app)
    db.init_app(app)
    login_manager.init_app(app)

    # User 모델의 user_loader 등록
    from .crud.models import User

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    Migrate(app, db)

    # crud 블루프린트 등록
    from .crud import views as crud_views
    from .auth import views as auth_views
    app.register_blueprint(crud_views.crud, url_prefix="/crud")
    app.register_blueprint(auth_views.auth, url_prefix="/auth")

    return app
