from flask import Flask, render_template_string, request, redirect, url_for

app = Flask(__name__)

# ---------------- HOME PAGE ----------------
home_page = """
<!DOCTYPE html>
<html>
<head>
    <title>Home</title>
    <style>
        body{
            font-family: Arial;
            background:#f4f4f4;
            text-align:center;
            margin:0;
        }

        nav{
            background:#333;
            padding:15px;
        }

        nav a{
            color:white;
            text-decoration:none;
            margin:15px;
            font-size:18px;
        }

        .container{
            padding:50px;
        }

        h1{
            color:#333;
        }

        .btn{
            background:#007BFF;
            color:white;
            padding:10px 20px;
            border:none;
            border-radius:5px;
            text-decoration:none;
        }
    </style>
</head>
<body>

<nav>
    <a href="/">Home</a>
    <a href="/about">About</a>
    <a href="/services">Services</a>
    <a href="/gallery">Gallery</a>
    <a href="/contact">Contact</a>
    <a href="/login">Login</a>
    <a href="/register">Register</a>
</nav>

<div class="container">
    <h1>Welcome to My Flask Website</h1>
    <p>This website is created using Flask, HTML, and CSS.</p>
</div>

</body>
</html>
"""

# ---------------- ABOUT PAGE ----------------
about_page = """
<!DOCTYPE html>
<html>
<head>
    <title>About</title>
    <style>
        body{
            font-family:Arial;
            background:#eef;
            text-align:center;
        }

        nav{
            background:#333;
            padding:15px;
        }

        nav a{
            color:white;
            text-decoration:none;
            margin:15px;
        }

        .container{
            padding:50px;
        }
    </style>
</head>
<body>

<nav>
    <a href="/">Home</a>
    <a href="/about">About</a>
    <a href="/services">Services</a>
    <a href="/gallery">Gallery</a>
    <a href="/contact">Contact</a>
</nav>

<div class="container">
    <h1>About Us</h1>
    <p>We create modern websites using Flask framework.</p>
</div>

</body>
</html>
"""

# ---------------- SERVICES PAGE ----------------
services_page = """
<!DOCTYPE html>
<html>
<head>
    <title>Services</title>
    <style>
        body{
            font-family:Arial;
            background:#fff3cd;
            text-align:center;
        }

        nav{
            background:#333;
            padding:15px;
        }

        nav a{
            color:white;
            text-decoration:none;
            margin:15px;
        }

        .container{
            padding:50px;
        }

        ul{
            list-style:none;
        }

        li{
            padding:10px;
        }
    </style>
</head>
<body>

<nav>
    <a href="/">Home</a>
    <a href="/about">About</a>
    <a href="/services">Services</a>
    <a href="/gallery">Gallery</a>
    <a href="/contact">Contact</a>
</nav>

<div class="container">
    <h1>Our Services</h1>

    <ul>
        <li>Web Development</li>
        <li>Python Programming</li>
        <li>Frontend Designing</li>
        <li>Flask Applications</li>
    </ul>
</div>

</body>
</html>
"""

# ---------------- GALLERY PAGE ----------------
gallery_page = """
<!DOCTYPE html>
<html>
<head>
    <title>Gallery</title>

    <style>
        body{
            font-family:Arial;
            text-align:center;
            background:#f8f9fa;
        }

        nav{
            background:#333;
            padding:15px;
        }

        nav a{
            color:white;
            text-decoration:none;
            margin:15px;
        }

        .container{
            padding:40px;
        }

        img{
            width:250px;
            height:180px;
            margin:10px;
            border-radius:10px;
        }
    </style>
</head>

<body>

<nav>
    <a href="/">Home</a>
    <a href="/about">About</a>
    <a href="/services">Services</a>
    <a href="/gallery">Gallery</a>
    <a href="/contact">Contact</a>
</nav>

<div class="container">
    <h1>Gallery</h1>

    <img src="https://picsum.photos/300/200?1">
    <img src="https://picsum.photos/300/200?2">
    <img src="https://picsum.photos/300/200?3">
</div>

</body>
</html>
"""

# ---------------- CONTACT PAGE ----------------
contact_page = """
<!DOCTYPE html>
<html>
<head>
    <title>Contact</title>

    <style>
        body{
            font-family:Arial;
            background:#d4edda;
            text-align:center;
        }

        nav{
            background:#333;
            padding:15px;
        }

        nav a{
            color:white;
            text-decoration:none;
            margin:15px;
        }

        .container{
            padding:40px;
        }

        input, textarea{
            width:300px;
            padding:10px;
            margin:10px;
        }

        button{
            padding:10px 20px;
            background:#28a745;
            color:white;
            border:none;
        }
    </style>
</head>

<body>

<nav>
    <a href="/">Home</a>
    <a href="/about">About</a>
    <a href="/services">Services</a>
    <a href="/gallery">Gallery</a>
    <a href="/contact">Contact</a>
</nav>

<div class="container">
    <h1>Contact Us</h1>

    <form>
        <input type="text" placeholder="Enter Name"><br>
        <input type="email" placeholder="Enter Email"><br>
        <textarea placeholder="Enter Message"></textarea><br>
        <button>Send</button>
    </form>
</div>

</body>
</html>
"""

# ---------------- LOGIN PAGE ----------------
login_page = """
<!DOCTYPE html>
<html>
<head>
    <title>Login</title>

    <style>
        body{
            font-family:Arial;
            background:#f8d7da;
            text-align:center;
        }

        .container{
            margin-top:100px;
        }

        input{
            width:300px;
            padding:10px;
            margin:10px;
        }

        button{
            padding:10px 20px;
            background:#007BFF;
            color:white;
            border:none;
        }
    </style>
</head>

<body>

<div class="container">
    <h1>Login</h1>

    <form method="POST">
        <input type="text" name="username" placeholder="Username"><br>
        <input type="password" name="password" placeholder="Password"><br>

        <button type="submit">Login</button>
    </form>

    <p>{{ message }}</p>
</div>

</body>
</html>
"""

# ---------------- REGISTER PAGE ----------------
register_page = """
<!DOCTYPE html>
<html>
<head>
    <title>Register</title>

    <style>
        body{
            font-family:Arial;
            background:#cce5ff;
            text-align:center;
        }

        .container{
            margin-top:100px;
        }

        input{
            width:300px;
            padding:10px;
            margin:10px;
        }

        button{
            padding:10px 20px;
            background:#28a745;
            color:white;
            border:none;
        }
    </style>
</head>

<body>

<div class="container">
    <h1>Registration</h1>

    <form method="POST">
        <input type="text" name="name" placeholder="Enter Name"><br>
        <input type="email" name="email" placeholder="Enter Email"><br>
        <input type="password" name="password" placeholder="Enter Password"><br>

        <button type="submit">Register</button>
    </form>

    <p>{{ message }}</p>
</div>

</body>
</html>
"""

# ---------------- ROUTES ----------------

@app.route('/')
def home():
    return render_template_string(home_page)

@app.route('/about')
def about():
    return render_template_string(about_page)

@app.route('/services')
def services():
    return render_template_string(services_page)

@app.route('/gallery')
def gallery():
    return render_template_string(gallery_page)

@app.route('/contact')
def contact():
    return render_template_string(contact_page)

@app.route('/login', methods=['GET', 'POST'])
def login():
    message = ""

    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        if username == "admin" and password == "1234":
            message = "Login Successful!"
        else:
            message = "Invalid Username or Password"

    return render_template_string(login_page, message=message)

@app.route('/register', methods=['GET', 'POST'])
def register():
    message = ""

    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']

        message = f"Registration Successful for {name}"

    return render_template_string(register_page, message=message)

# ---------------- MAIN ----------------

if __name__ == '__main__':
    app.run(debug=True)