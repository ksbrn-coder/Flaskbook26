from datetime import datetime

from apps.app import db, login_manager
# from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

# db.Model을 상속한 User 클래스를 작성한다.
class User(db.Model):
    # 테이블명을 지정한다.
    __tablename__ = "users"
    # 컬럼을 정의한다.
    id = db.Column(db.Integer, primary_key=True) # id - 정수 타입의 기본 키
    username = db.Column(db.String, index=True) # 사용자명 - 문자열 타입으로 인덱싱 처리
    email = db.Column(db.String, unique=True, index=True) # 이메일 - 문자열 타입으로 유니크하게 인덱싱
    password_hash = db.Column(db.String) # 암호 - 문자열 타입
    created_at = db.Column(db.DateTime, default=datetime.now) # 생성일 - 날짜 타입 
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now) # 수정일 - 날짜 타입 / 업데이트는 현재 시간

    # 비밀번호를 설정하기 위한 프로퍼티 (캡슐화 : 직접 수정 불가능하게 속성 처리)
    @property
    def password(self):
        raise AttributeError("읽어들일 수 없음")
    
    # 비밀번호를 설정하기 위해 setter 함수로 해시화한 비밀번호를 설정한다.
    @password.setter
    def password(self, password):
        self.password_hash = generate_password_hash(password)

    # 비밀번호 체크
    def verify_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    # 이메일 주소 중복 체크를 한다
    def is_duplicate_email(self):
        return User.query.filter_by(email=self.email).first() is not None

# 로그인하고 있는 사용자 정보를 취득하는 함수를 작성한다
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))