import modules.SayHello as App

def main():
    """
    アプリケーションのメイン処理を実行します。
    """
    app = App.SayHello("Git")
    app.say()

if __name__ == '__main__':
    main()