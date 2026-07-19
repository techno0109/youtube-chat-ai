from pathlib import Path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow


# YouTube Data APIで使用する権限
SCOPES = ["https://www.googleapis.com/auth/youtube.readonly"]

# プロジェクトのルートフォルダ
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# 認証ファイルの場所
CLIENT_SECRET_FILE = PROJECT_ROOT / "client_secret.json"
TOKEN_FILE = PROJECT_ROOT / "data" / "token.json"


def get_credentials() -> Credentials:
    """
    YouTube Data API用の認証情報を取得する。

    token.jsonが有効なら再利用し、
    無効または存在しない場合はブラウザ認証を行う。
    """
    credentials = None

    if TOKEN_FILE.exists():
        credentials = Credentials.from_authorized_user_file(
            str(TOKEN_FILE),
            SCOPES,
        )

    if credentials and credentials.expired and credentials.refresh_token:
        credentials.refresh(Request())

    if not credentials or not credentials.valid:
        if not CLIENT_SECRET_FILE.exists():
            raise FileNotFoundError(
                f"認証ファイルが見つかりません: {CLIENT_SECRET_FILE}"
            )

        flow = InstalledAppFlow.from_client_secrets_file(
            str(CLIENT_SECRET_FILE),
            SCOPES,
        )
        credentials = flow.run_local_server(port=0)

    TOKEN_FILE.parent.mkdir(parents=True, exist_ok=True)
    TOKEN_FILE.write_text(
        credentials.to_json(),
        encoding="utf-8",
    )

    return credentials