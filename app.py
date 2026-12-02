
from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "change-this-to-a-random-secret-key"

def init_game():
    session["memo"] = False
    session["book"] = False
    session["unlocked"] = False
    session["cleared"] = False

@app.route("/", methods=["GET", "POST"])
def index():

    if "memo" not in session:
        init_game()

    message = "研究室を探索して脱出しよう！"

    if request.method == "POST":
        action = request.form.get("action")

        if action == "desk":
            session["memo"] = True
            message = "📝 研究メモを発見！青い本に秘密があるようだ。"

        elif action == "shelf":
            session["book"] = True
            message = "📘 青い本を発見！数字は「3 - 1 - 4」。"

        elif action == "computer":
            if session["memo"] and session["book"]:
                message = "💻 コンピューターが暗証番号を要求している。"
            else:
                message = "💻 まだ手がかりが足りない。机と本棚を調べよう。"

        elif action == "password":
            code = request.form.get("code", "").strip()

            if session["memo"] and session["book"]:
                if code == "314":
                    session["unlocked"] = True
                    message = "🔓 正解！セキュリティロックが解除された！"
                else:
                    message = "❌ 暗証番号が違います。もう一度考えよう。"
            else:
                message = "⚠️ 先に机と本棚を調べてください。"

        elif action == "door":
            if session["unlocked"]:
                session["cleared"] = True
                message = "🎉 脱出成功！研究室から無事に脱出しました！"
            else:
                message = "🚪 扉はロックされている。暗証番号を解こう。"

        elif action == "reset":
            init_game()
            message = "ゲームを最初から開始しました！"

    items = []

    if session["memo"]:
        items.append("📝 研究メモ")
    if session["book"]:
        items.append("📘 青い本")
    if session["unlocked"]:
        items.append("🔓 ロック解除済み")

    return render_template(
        "index.html",
        message=message,
        items=items,
        state=session
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=7860)
