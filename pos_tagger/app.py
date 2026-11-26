
from flask import Flask, render_template, request, redirect, url_for, session
import post_agging
import text_analyzer

app = Flask(__name__)
app.secret_key = "pos_tagger_secret_key"


@app.route("/", methods=["GET", "POST"])
def func():

    if request.method == "POST":

        text = request.form.get("text", "")

        if text.strip():

            tagged = post_agging.pos_tagger(text)
            analyzed = text_analyzer.text_analyzer(text)

            session["tagged"] = tagged
            session["analyzed"] = analyzed
            session["text"] = text

            return redirect(url_for("func"))

        return redirect(url_for("func"))

    tagged = session.pop("tagged", None)
    analyzed = session.pop("analyzed", None)
    text = session.pop("text", "")

    return render_template(
        "index.html",
        tagged=tagged,
        analyzed=analyzed,
        text=text,
        result_ready=tagged is not None
    )


if __name__ == "__main__":
    app.run(debug=True)
