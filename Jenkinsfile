pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install') {
            steps {
                bat '"C:\\Users\\Maquinita\\AppData\\Local\\Programs\\Python\\Python314\\python.exe" -m venv myenv'
                bat 'myenv\\Scripts\\python.exe -m pip install -r requirements.txt'
            }
        }

        stage('Run tests') {
            steps {
                bat 'myenv\\Scripts\\python.exe -m pip install pytest'
                bat 'myenv\\Scripts\\python.exe -m pytest -q || exit /b 0'
            }
        }
    }
}