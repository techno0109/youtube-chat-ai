from googleapiclient.discovery import build

from youtube.auth import get_credentials


def get_youtube():
    """
    YouTube Data APIクライアントを返す
    """
    credentials = get_credentials()

    youtube = build(
        "youtube",
        "v3",
        credentials=credentials,
    )

    return youtube