import os

from app import create_app

HOST = "0.0.0.0"
PORT = int(os.getenv("PORT")) if os.getenv("PORT") else 20455

app = create_app()


def main():
    app.run(host=HOST, port=PORT, debug=True)


if __name__ == "__main__":
    main()
