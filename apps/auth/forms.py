from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Email, Length

class SignupForm(FlaskForm):
    username = StringField(
        "사용자명",
        validators=[
            DataRequired(message="사용자명은 필수입니다."),
            Length(min=1, max=30, message="30자 이내로 입력해 주세요.")
        ]
    )
    email = StringField(
        "메일 주소",
        validators=[
            DataRequired(message="메일 주소는 필수입니다."),
            Email(message="메일 주소 형식으로 입력해 주세요.")
        ],
    )
    password = PasswordField(
        "비밀번호",
        validators=[DataRequired(message="비밀번호는 필수입니다.")])
    submit = SubmitField("신규 등록")

class LoginForm(FlaskForm):
    email = StringField(
        "메일 주소",
        validators=[
            DataRequired(message="이메일 주소는 필수입니다."),
            Email(message="이메일 주소 형식으로 입력해 주세요.")
        ],
    )
    password = PasswordField(
        "비밀번호",
        validators=[DataRequired(message="비밀번호는 필수입니다.")])
    submit = SubmitField("로그인")