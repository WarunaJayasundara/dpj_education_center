from flask import Flask, render_template, session, redirect, url_for, request
import os
from data import SITE, CONTACT, SUBJECTS

app = Flask(__name__)
app.secret_key = "dpj-education-center-secret"



def get_lang():
    return session.get("lang", "en")

def find_subject(slug):
    return next((s for s in SUBJECTS if s["slug"] == slug), None)

def find_teacher(slug):
    for s in SUBJECTS:
        for t in s["teachers"]:
            if t["slug"] == slug:
                return s, t
    return None, None


@app.context_processor
def inject_globals():
    return dict(
        SITE=SITE,
        CONTACT=CONTACT,
        SUBJECTS=SUBJECTS,
        lang=get_lang()
    )


#  Routes 
@app.route("/")
def home():
    gallery_path = os.path.join(app.static_folder, "img/gallery")
    gallery_images = []
    if os.path.exists(gallery_path):
        gallery_images = [
            img for img in os.listdir(gallery_path)
            if img.lower().endswith(("jpg", "jpeg", "png", "webp"))
        ]
    return render_template("home.html", gallery_images=gallery_images)


@app.route("/subjects")
def subjects_index():
    return render_template("subjects_index.html")


@app.route("/subject/<slug>")
def subject_page(slug):
    subject = find_subject(slug)
    if not subject:
        return render_template("404.html"), 404
    return render_template("subject_page.html", subject=subject)


@app.route("/teacher/<slug>")
def teacher_page(slug):
    subject, teacher = find_teacher(slug)
    if not teacher:
        return render_template("404.html"), 404

    # Auto load teacher gallery images
    gallery_folder = os.path.join(app.static_folder, "img", "teachers", "gallery", teacher["slug"])
    gallery_images = []
    if os.path.exists(gallery_folder):
        gallery_images = [
            img for img in os.listdir(gallery_folder)
            if img.lower().endswith(("jpg", "jpeg", "png", "webp"))
        ]
    teacher["gallery"] = gallery_images

    return render_template("teacher_page.html", subject=subject, teacher=teacher)


@app.route("/contact")
def contact():
    map_embed = (
        "https://www.google.com/maps/embed?pb="
        "!1m18!1m12!1m3!1d15838.906440711224!"
        "2d79.99114361735225!3d7.041380967620511!"
        "2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!"
        "3m3!1m2!1s0x3ae2f900253b10ed%3A0xf423e39f749dda45!"
        "2sDPJ%20Education%20Center!5e0!3m2!1sen!2slk!4v1761833078678!5m2!1sen!2slk"
    )
    return render_template("contact.html", map_embed=map_embed)


@app.route("/lang/<code>")
def switch_language(code):
    if code not in ("en", "si"):
        code = "en"
    session["lang"] = code
    ref = request.headers.get("Referer")
    return redirect(ref or url_for("home"))



@app.errorhandler(404)
def not_found(_):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True)
