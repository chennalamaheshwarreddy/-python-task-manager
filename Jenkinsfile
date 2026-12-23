pipeline {
    agent any

    options {
        skipDefaultCheckout(true)
    }

    stages {

        stage('Checkout') {
            steps {
                echo 'Downloading project from GitHub...'
                checkout scm
            }
        }

        stage('Build Test Image') {
            steps {
                echo 'Building Python 3.14 test image...'
                sh 'docker build -f ci.Dockerfile -t task-manager-tests:${BUILD_NUMBER} .'
            }
        }

        stage('Run Tests') {
            steps {
                echo 'Running Pytest...'
                sh 'docker run --rm task-manager-tests:${BUILD_NUMBER}'
            }
        }

        stage('Build Application Image') {
            steps {
                echo 'Building Flask application image...'
                sh 'docker build -t python-task-manager:${BUILD_NUMBER} .'
            }
        }
    }

    post {
        success {
            echo 'CI/CD pipeline completed successfully!'
        }

        failure {
            echo 'Pipeline failed. Check the logs.'
        }
    }
}
