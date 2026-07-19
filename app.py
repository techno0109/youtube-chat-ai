from youtube.api import get_youtube


def main():
    youtube = get_youtube()

    print("YouTube APIへ接続しました。")
    print(type(youtube))


if __name__ == "__main__":
    main()