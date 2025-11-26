pipeline {
    agent any
    
    environment {
        DOCKERHUB_USERNAME = 'dockerHarshSinha'
        IMAGE_NAME = 'todo-app'
        IMAGE_TAG = "${BUILD_NUMBER}"

        GITHUB_CREDS = credentials('Github-JenkinCreds')
        DOCKERHUB_CREDS = credentials('Docker-Jenkins')

        PYTHON = '/usr/local/bin/python3'
    }
    
    stages {

        stage('Checkout') {
            steps {
                echo "Pulling code from GitHub..."
                git branch: 'main',
                    url: 'https://github.com/iHarshSinha/todoapp.git',
                    credentialsId: 'Github-JenkinCreds'
            }
        }

        stage('Build - Install Dependencies') {
            steps {
                echo "Setting up Python virtual environment..."
                sh """
                    "$PYTHON" -m venv venv
                    venv/bin/python -m pip install --upgrade pip
                    venv/bin/python -m pip install -r requirements.txt
                    venv/bin/python -m pip install pytest
                """
            }
        }

        stage('Run Tests') {
            steps {
                echo "Running Python tests..."
                sh """
                    venv/bin/python -m pytest tests/test_todo.py -v
                """
            }
        }

        stage('Build Docker Image') {
            steps {
                echo "Building Docker image..."
                sh "docker build -t $DOCKERHUB_USERNAME/$IMAGE_NAME:$IMAGE_TAG ."
                sh "docker build -t $DOCKERHUB_USERNAME/$IMAGE_NAME:latest ."
            }
        }

        stage('Push to Docker Hub') {
            steps {
                echo "Pushing Docker image..."
                sh "echo $DOCKERHUB_CREDS_PSW | docker login -u $DOCKERHUB_CREDS_USR --password-stdin"
                sh "docker push $DOCKERHUB_USERNAME/$IMAGE_NAME:$IMAGE_TAG"
                sh "docker push $DOCKERHUB_USERNAME/$IMAGE_NAME:latest"
                sh "docker logout"
            }
        }

        stage('Verify Docker Image') {
            steps {
                sh "docker images | grep $IMAGE_NAME"
            }
        }
    }

    post {
        success {
            echo "✓ Pipeline completed successfully!"
        }
        failure {
            echo "✗ Pipeline failed!"
        }
        always {
            cleanWs()
        }
    }
}