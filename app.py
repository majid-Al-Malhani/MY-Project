from flask import Flask, render_template
# استيراد قائمة Posts مباشرة من ملف Data.py
from Data import Posts 

app = Flask(__name__, static_folder='.')

@app.route('/')
def home():
    return render_template('Lay-out.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/works')
def works():
    return render_template('works.html', posts=Posts)


@app.route('/post/<int:post_id>')
def post_detail(post_id):
    selected_post = next((p for p in Posts if p['id'] == post_id), None)

    
    if selected_post is None:
        return "Post not found", 404
        
    return render_template('post.html', post=selected_post)

if __name__ == '__main__':
    app.run(debug=True)