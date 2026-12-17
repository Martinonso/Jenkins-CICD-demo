pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Retrieving source code'
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    python3 -m venv .venv
                    .venv/bin/pip install -r requirements.txt
                '''
            }
        }

        stage('Run Tests') {
            steps {
                sh '.venv/bin/pytest --junitxml=test-results.xml'
            }
        }

        stage('Build Success') {
            steps {
                echo 'Application build completed successfully!'
            }
        }
    }

    post {
        always {
            junit allowEmptyResults: true,
                  testResults: 'test-results.xml'

            archiveArtifacts artifacts: 'test-results.xml',
                         allowEmptyArchive: true
        }
    }
}
