from flask import Flask, render_template, request, redirect, url_for, session

# Initialize the Flask app
app = Flask(__name__)

# Secret key for session management (should be kept secret in production)
app.secret_key = 'super_secret_key'

# In-memory "database" to store users' credentials (username:password)
users = {}

# Route for the homepage
@app.route('/')
def home():
    # Redirect to the login page when accessing the root URL
    return redirect(url_for('login'))

# Route for the login page
@app.route('/login', methods=['GET', 'POST'])
def login():
    # Handle POST request when the user submits the login form
    if request.method == 'POST':
        # Extract username and password from the form
        username = request.form['username']
        password = request.form['password']

        # Check if the username exists and the password matches
        if username in users and users[username] == password:
            # Store the username in the session to mark the user as logged in
            session['username'] = username
            # Redirect to the dashboard page upon successful login
            return redirect(url_for('dashboard'))
        else:
            # Return an error message if credentials are invalid
            return "Invalid credentials", 401

    # Render the login page for GET requests
    return render_template('login.html')

# Route for the registration page
@app.route('/register', methods=['GET', 'POST'])
def register():
    # Handle POST request when the user submits the registration form
    if request.method == 'POST':
        # Extract username and password from the form
        username = request.form['username']
        password = request.form['password']

        # Check if the username already exists
        if username in users:
            # Return an error message if the username is already taken
            return "Username already exists", 400

        # Add the new user to the "database"
        users[username] = password
        # Redirect to the login page after successful registration
        return redirect(url_for('login'))

    # Render the registration page for GET requests
    return render_template('register.html')

# Route for the user dashboard
@app.route('/dashboard')
def dashboard():
    # Check if the user is logged in by checking if 'username' is in session
    if 'username' not in session:
        # If not logged in, redirect to the login page
        return redirect(url_for('login'))

    # Render the dashboard page with the username from the session
    return render_template('dashboard.html', username=session['username'])

# Route for logging out
@app.route('/logout')
def logout():
    # Remove the 'username' from the session to log out the user
    session.pop('username', None)
    # Redirect to the login page after logging out
    return redirect(url_for('login'))

# Run the app with debugging enabled (for development)
if __name__ == '__main__':
    app.run(debug=True)
