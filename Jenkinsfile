pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Test') {
            steps {
                sh '''
                    docker run --rm -v "$(pwd)":/app -w /app python:3.12-slim \
                        bash -c "pip install --no-cache-dir -r requirements.txt pytest && pytest -v"
                '''
            }
        }

        stage('Build') {
            steps {
                sh 'docker build -t student-grade-manager:v1 .'
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    docker rm -f grade-manager || true
                    docker run -d --name grade-manager -p 5000:5000 student-grade-manager:v1
                '''
            }
        }

        stage('Verify') {
            steps {
                sh '''
                    sleep 3
                    curl -f http://127.0.0.1:5000/ > /dev/null
                    echo "Application deployed successfully."
                '''
            }
        }
    }
}
