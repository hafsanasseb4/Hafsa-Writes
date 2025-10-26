


from flask import Flask, render_template
import requests

app = Flask(__name__)

# ✅ Step 1: Get JSON data properly
response = requests.get("https://api.npoint.io/43644ec4f0013682fc0d")
all_posts = response.json()

# ✅ Step 2: If API returns a dictionary, extract 'posts' list
if isinstance(all_posts, dict):
    all_posts = all_posts.get("posts", [])  # agar key 'posts' hai to nikaal lo

# ✅ Home route
@app.route('/')
def get_all_posts():
    return render_template("index.html", all_posts=all_posts)

# ✅ Post page route
@app.route("/post/<int:index>")
def show_post(index):
    requested_post = None
    for blog_post in all_posts:
        if blog_post["id"] == index:
            requested_post = blog_post
    return render_template("post.html", post=requested_post)

# ✅ About page
@app.route("/about")
def about():
    return render_template("about.html")

# ✅ Contact page
@app.route("/contact")
def contact():
    return render_template("contact.html")

# ✅ Run app
if __name__ == "__main__":
    app.run(debug=True)
