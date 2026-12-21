from flask import Flask
# Create a Flask application
app = Flask(__name__)
#Create the homepage route
@app.route("/")
def home():
	return "<h1>Welcome to My Python Task Manager!</h1><p>My first Flask application is running successfully. </p>"

#Run the Flask applicaion
if __name__ == "__main__":
	app.run(debug=True)
