
pipeline {
    agent any
    stages {
        stage('Checkout') {
            steps { checkout scm }
        }
        stage('Install') {
            steps {
                sh 'python3 -m venv myenv'
                sh '. myenv/bin/activate && pip install -r requirements.txt'
            }
        } 
        stage('Run tests') {
            steps {
                sh '. myenv/bin/activate && python -m pip install pytest'
                sh '. myenv/bin/activate && python -m pytest -q'
            }
        }
    }
}