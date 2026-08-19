pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/Subasri8122005/network-security-devsecops.git'
            }
        }

        stage('Build Docker Image') {
            steps {
                bat 'docker build -t network-security-app:latest .'
            }
        }

        stage('Trivy Security Scan') {
            steps {
                bat 'docker run --rm -v /var/run/docker.sock:/var/run/docker.sock aquasec/trivy:latest image network-security-app:latest'
            }
        }

        stage('Check Kubernetes') {
            steps {
                bat 'kubectl version --client'
                bat 'kubectl get nodes'
            }
        }
        stage('Deploy to Kubernetes') {
            steps {
                bat 'kubectl apply -f k8s/'
            }
        }
    }
}
