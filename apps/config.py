from pathlib import Path

basedir = Path(__file__).parent.parent

class BaseConfig:
    SECRET_KEY = "032909011SFFF"
    WTF_CSRF_SECRET_KEY = "21235AAF560"

# BaseConfig 클래스를 상속하여 LocalConfig 클래스를 작성한다.
class LocalConfig(BaseConfig):
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{basedir / 'local.sqlite'}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ECHO = True # 실행한 SQL을 콘솔 로그에서 확인할 수 있도록 설정

# BaseConfig 클래스를 상속하여 TestingConfig 클래스를 작성한다.
class TestingConfig(BaseConfig):
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{basedir / 'testing.sqlite'}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    WTF_CSRF_ENABLED = False # 테스트 환경에서는 CSRF 보호를 비활성화한다.

# config 사전에 매핑한다.
config = {
    "testing": TestingConfig,
    "local": LocalConfig
}