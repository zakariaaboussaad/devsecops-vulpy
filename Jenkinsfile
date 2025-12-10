pipeline {
    agent any

    environment {
        TRIVY_TEMPLATE = "${WORKSPACE}/trivy-html.tpl"
        IMAGE_NAME = "ahmed0987/vulpy-bad"   
        IMAGE_TAG      = "latest"           
    }

    stages {
        // ========== Préparer le template Trivy ==========
        stage('Prepare Trivy HTML template') {
            steps {
                sh '''
                mkdir -p ${WORKSPACE}/reports
                if [ ! -f "${TRIVY_TEMPLATE}" ]; then
                    apt-get update && apt-get install -y curl
                    curl -sSL -o ${TRIVY_TEMPLATE} https://raw.githubusercontent.com/aquasecurity/trivy/main/contrib/html.tpl
                fi
                '''
            }
        }

        // ========== SAST avec Bandit ==========
        stage('SAST - Bandit') {
            steps {
                sh '''
                # Créer venv si nécessaire
                if [ ! -d "/var/jenkins_home/bandit-venv" ]; then
                    python3 -m venv /var/jenkins_home/bandit-venv
                    . /var/jenkins_home/bandit-venv/bin/activate
                    pip install bandit
                fi

                . /var/jenkins_home/bandit-venv/bin/activate

                cd /vulpy
                bandit -r bad -f html -o ${WORKSPACE}/reports/bandit-bad.html || true
                bandit -r good -f html -o ${WORKSPACE}/reports/bandit-good.html || true
                '''
            }
        }

        // ========== SCA avec Trivy ==========
        stage('SCA - Trivy: requirements.txt') {
            steps {
                sh '''
                cd /vulpy
                trivy fs --format template --template ${TRIVY_TEMPLATE} --output ${WORKSPACE}/reports/trivy-requirements.html requirements.txt || true
                '''
            }
        }

        stage('SCA - Trivy: Dependances') {
            steps {
                sh '''
                cd /vulpy
                trivy fs --scanners vuln --format template --template ${TRIVY_TEMPLATE} --output ${WORKSPACE}/reports/trivy-deps.html . || true
                '''
            }
        }

        stage('SCA - Trivy: Transitives') {
            steps {
                sh '''
                cd /vulpy
                python3 -m venv /tmp/scan-venv
                . /tmp/scan-venv/bin/activate
                pip install -r requirements.txt
                pip freeze > ${WORKSPACE}/reports/all-deps.txt
                trivy fs --format template --template ${TRIVY_TEMPLATE} --output ${WORKSPACE}/reports/trivy-transitives.html ${WORKSPACE}/reports/all-deps.txt || true
                '''
            }
        }

        stage('SCA - Trivy: Fichiers projet') {
            steps {
                sh '''
                cd /vulpy
                trivy fs --scanners secret,config --format template --template ${TRIVY_TEMPLATE} --output ${WORKSPACE}/reports/trivy-files.html . || true
                '''
            }
        }

        stage('SCA - Trivy: Supply-chain') {
            steps {
                sh '''
                cd /vulpy
                trivy fs --format template --template ${TRIVY_TEMPLATE} --output ${WORKSPACE}/reports/trivy-supply-chain.html . || true
                '''
            }
        }

        stage('Archiver rapports SAST + SCA') {
            steps {
                sh '''
                echo "=== Rapports disponibles ==="
                ls -lh ${WORKSPACE}/reports/
                '''
            }
        }

        // ========== Build et Scan Image ==========
        stage('Build Docker Image') {
            steps {
                sh '''
                cd /vulpy
                docker build -t ${IMAGE_NAME}:${IMAGE_TAG} .
                '''
            }
        }

        stage('Scan Docker Image') {
            steps {
                sh '''
                cd /vulpy
                trivy image --format template --template ${TRIVY_TEMPLATE} --output ${WORKSPACE}/reports/trivy-docker.html ${IMAGE_NAME}:${IMAGE_TAG} || true
                trivy image ${IMAGE_NAME}:${IMAGE_TAG}
                '''
            }
        }

        stage('Push Docker Image') {
            steps { 
                script {
                    withDockerRegistry(credentialsId: 'docker_hub_token', url: '', toolName: 'docker') {
                        echo "Pushing Docker image ${IMAGE_NAME}:${IMAGE_TAG} to Docker Hub..."
                        sh "docker push ${IMAGE_NAME}:${IMAGE_TAG}"
                    }
                }
            }
        }
    }

    post {
        always {
            archiveArtifacts artifacts: 'reports/**', allowEmptyArchive: true

            publishHTML([
                reportDir: 'reports',
                reportFiles: '''
                    bandit-bad.html,
                    bandit-good.html,
                    trivy-requirements.html,
                    trivy-deps.html,
                    trivy-transitives.html,
                    trivy-files.html,
                    trivy-supply-chain.html,
                    trivy-docker.html
                ''',
                reportName: 'Rapports SAST + SCA',
                allowMissing: true,
                alwaysLinkToLastBuild: true,
                keepAll: true
            ])
        }
    }
}
