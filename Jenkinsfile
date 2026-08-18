pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/Subasri8122005/network-security-devsecops.git'
            }
        }

        stage('Build') {
            steps {
                echo 'Building Network Security Application...'
            }
        }

    }
}
