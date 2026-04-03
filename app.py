from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    shoes = [
   "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=300",
"https://images.unsplash.com/photo-1600185365483-26d7a4cc7519?w=300",
"https://images.unsplash.com/photo-1595950653106-6c9ebd614d3a?w=300",
"https://images.unsplash.com/photo-1528701800489-20be3c4f4f1c?w=300",
"https://images.unsplash.com/photo-1584735175315-9d5df23be620?w=300",
"https://images.unsplash.com/photo-1608231387042-66d1773070a5?w=300",
"https://images.unsplash.com/photo-1596464716127-f2a82984de30?w=300",
"https://images.unsplash.com/photo-1600180758890-6b94519a8ba6?w=300"
    ]
    return render_template('index.html', shoes=shoes)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000)