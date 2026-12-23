Python Task Manager – CI/CD Automation with Jenkins and Docker

A Python Flask-based Task Management application with SQLite database integration, automated testing using Pytest, Docker containerization, and a Jenkins CI/CD pipeline for automated deployment.

Project Overview

This project demonstrates the development and deployment of a web application using modern DevOps practices.

Users can create, edit, delete, and manage tasks through a simple web interface. The application is containerized using Docker, tested automatically using Pytest, and deployed through a Jenkins pipeline integrated with GitHub.

Features

Add new tasks

Edit existing tasks

Mark tasks as completed or pending

Delete tasks

SQLite database integration

Automated application testing

Docker containerization

Jenkins CI/CD automation

Automatic GitHub change detection using Poll SCM

Persistent database storage using Docker volumes

Technology Stack

Technology

Purpose

Python 3.14

Backend programming

Flask

Web framework

SQLite

Database

HTML/CSS

Frontend

Pytest

Automated testing

Git & GitHub

Version control

Docker

Containerization

Jenkins

CI/CD automation

Ubuntu / WSL 2

Development environment

Project Architecture

GitHub Repository
       |
       v
     Jenkins
       |
       v
  Checkout Source
       |
       v
 Build Test Image
       |
       v
 Run Pytest
 (6 automated tests)
       |
       v
 Build Application Image
       |
       v
 Deploy Application
       |
       v
 Docker Container
       |
       v
 Flask Task Manager

Project Structure

python-task-manager/
│
├── app/
│   ├── __init__.py
│   ├── database.py
│   └── routes.py
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
├── tests/
│   └── test_app.py
│
├── jenkins/
│   └── Dockerfile
│
├── run.py
├── requirements.txt
├── Dockerfile
├── ci.Dockerfile
├── docker-compose.yml
├── Jenkinsfile
├── .dockerignore
└── .gitignore

Automated Testing

Pytest is used to validate the application's functionality.

The following six test cases are implemented:

Homepage loads successfully.

Add a new task.

Complete a task.

Edit an existing task.

Delete a task.

Prevent empty tasks from being added.

Test result: 6 passed.

Run tests locally:

python -m pytest -v

Run Locally

Clone the repository:

git clone https://github.com/chennalamaheshwarreddy/-python-task-manager.git

Navigate to the project:

cd -python-task-manager

Create a virtual environment:

python3 -m venv venv
source venv/bin/activate

Install dependencies:

pip install -r requirements.txt

Run the application:

python run.py

Open:

http://localhost:5000

Run Using Docker

Build the application image:

docker build -t python-task-manager .

Run the container:

docker run -d \
  --name task-manager \
  -p 5000:5000 \
  python-task-manager

Open:

http://localhost:5000

Run Using Docker Compose

Build and start the application:

docker compose up --build -d

Check running containers:

docker compose ps

Stop the application:

docker compose down

The named Docker volume preserves application database data when containers are stopped and recreated.

Jenkins CI/CD Pipeline

The project uses Jenkins to automate the build, testing, and deployment process.

Pipeline Stages

Checkout: Downloads the latest source code from GitHub.

Build Test Image: Builds a Docker image containing the application and testing dependencies.

Run Tests: Executes all six Pytest test cases.

Build Application Image: Builds the Flask application Docker image.

Deploy Application: Runs the newly built application image in a Docker container.

Automatic Build Trigger

Jenkins Poll SCM is configured with:

H/5 * * * *

This checks the GitHub repository approximately every five minutes and triggers a new pipeline build when changes are detected.

Deployment

The Jenkins deployment uses:

Docker container: task-manager-cd

Application port: 5002

Persistent volume: task-manager-cd-data

Application URL during local development:

http://localhost:5002

Key Learning Outcomes

Python Flask application development.

Database integration with SQLite.

Writing automated tests using Pytest.

Managing source code with Git and GitHub.

Creating and managing Docker images and containers.

Building Jenkins declarative pipelines.

Automating application testing and deployment.

Implementing GitHub-based CI/CD workflows.

Author

Maheshwar Reddy Chennala

GitHub: https://github.com/chennalamaheshwarreddy

