pipeline {
    agent any

    environment {
        TRIVY_TEMPLATE = "/usr/local/share/trivy-templates/html.tpl"
        IMAGE_NAME_BAD = "ahmed0987/vulpy-bad"
        IMAGE_NAME_GOOD = "ahmed0987/vulpy-good"
        IMAGE_TAG  = "latest"
        PROJECT_DIR = "/vulpy" 
        APP_PORT_BAD = "5000"
        APP_PORT_GOOD = "5001"
        CONTAINER_BAD = "vulpy-bad-app"
        CONTAINER_GOOD = "vulpy-good-app"
        CONTAINER_ZAP = "zap-dast"
    }

    stages {

        stage('Prepare Reports Directory') {
            steps {
                sh 'mkdir -p ${WORKSPACE}/reports'
            }
        }

        // ========== SAST avec Bandit ==========
        stage('SAST - Bandit') {
            steps {
                sh '''
                    # Créer venv pour Bandit si nécessaire
                    if [ ! -d "/var/jenkins_home/bandit-venv" ]; then
                        python3 -m venv /var/jenkins_home/bandit-venv
                        . /var/jenkins_home/bandit-venv/bin/activate
                        pip install bandit
                    fi

                    . /var/jenkins_home/bandit-venv/bin/activate
                    cd ${PROJECT_DIR}

                    bandit -r bad -f html -o ${WORKSPACE}/reports/bandit-bad.html || true
                    bandit -r good -f html -o ${WORKSPACE}/reports/bandit-good.html || true
                '''
            }
        }

        // ========== Installer dépendances Python ==========
         stage('Install Dependencies') {
            steps {
                sh '''
                 cd $PROJECT_DIR
                    echo "Creating virtual environment..."
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install -r requirements.txt
                '''
            }
        }
        
         // ========== Trivy FS Scan Requirements  ==========
       stage('Trivy FS Scan - Requirements') {
    steps {
        sh '''
            cd $PROJECT_DIR
            echo "Running Trivy scan on requirements.txt..."
            trivy fs requirements.txt \
                --scanners vuln \
                --format template \
                --template "@$TRIVY_TEMPLATE" \
                -o $WORKSPACE/reports/trivy-requirements.html
            echo "Trivy report generated: trivy-requirements.html"
        '''
    }
}

        stage('Trivy FS Scan ') {
            steps {
                sh '''
                    cd $PROJECT_DIR
                    echo "Running Trivy filesystem scan bad..."
                    trivy fs . \
                        --scanners vuln,secret,misconfig \
                        --format template \
                        --template "@$TRIVY_TEMPLATE" \
                         -o $WORKSPACE/reports/trivy.html
                    echo "Trivy report generated: trivy.html"
                '''
            }
        }

        // ========== Build Docker Image Bad ==========
        stage('Build Docker Image Bad') {
            steps {
                sh '''
                    cd $PROJECT_DIR
                    docker build -t $IMAGE_NAME_BAD:$IMAGE_TAG  -f Dockerfile.bad .
                '''
            }
        }

        // ========== Build Docker Image Good ==========
        stage('Build Docker Image Good') {
            steps {
                sh '''
                    cd $PROJECT_DIR
                    docker build -t $IMAGE_NAME_GOOD:$IMAGE_TAG -f Dockerfile.good .
                '''
            }
        }
        
         // ========== Scan Docker Image bad ==========
        stage('Scan Docker Image Bad') {
                steps {
                    sh """
                        trivy image --scanners vuln,secret,license \
                            --format template \
                            --template "@$TRIVY_TEMPLATE" \
                            -o $WORKSPACE/reports/trivy-image-bad.html \
                            $IMAGE_NAME_BAD:$IMAGE_TAG
                    """
                }
            }

        // ========== Scan Docker Image Good ==========
        stage('Scan Docker Image Good') {
            steps {
                sh """
                    trivy image --scanners vuln,secret,license \
                        --format template \
                        --template "@$TRIVY_TEMPLATE" \
                        -o $WORKSPACE/reports/trivy-image-good.html \
                        $IMAGE_NAME_GOOD:$IMAGE_TAG
                """
            }
        }
        
        stage('DAST - prepare ') {
             steps {
        sh '''
         cd $PROJECT_DIR
        
        mkdir -p $WORKSPACE/reports_dast
        chmod 777 $WORKSPACE/reports_dast
        '''
    }
        }
          // ========== DAST - OWASP ZAP Scan Bad ==========
        stage('DAST - OWASP ZAP bad') {
             steps {
        sh '''
         cd $PROJECT_DIR
         
       # Run the "bad" app container
        docker rm -f $CONTAINER_BAD || true
        docker run -d --name $CONTAINER_BAD  -p $APP_PORT_BAD:5000 $IMAGE_NAME_BAD:$IMAGE_TAG
        
        echo "=== Attente du démarrage du conteneur... ==="
        sleep 10

        docker rm -f zap-dast || true
          docker run --rm \
          --add-host=host.docker.internal:host-gateway \
          -u 0:0 \
          -v "$WORKSPACE/reports_dast:/zap/wrk" \
          zaproxy/zap-stable zap-baseline.py \
          -t http://host.docker.internal:$APP_PORT_BAD/ \
          -r zap_report_bad.html \
          -w zap_report_bad.md \
        -J zap_report_bad.json \
         || true
                
        echo "===== Contenu de reports_dast apres ZAP ====="
        ls -al $WORKSPACE/reports_dast || echo "reports_dast introuvable"
        '''
    }
        }
        // ========== DAST - OWASP ZAP Scan GOOD ==========
         stage('DAST - OWASP ZAP good') {
             steps {
        sh '''
         cd $PROJECT_DIR
         
       # Run the "good" app container
        docker rm -f $CONTAINER_GOOD || true
        docker run -d --name $CONTAINER_GOOD  -p $APP_PORT_GOOD:5001 $IMAGE_NAME_GOOD:$IMAGE_TAG
        
        echo "=== Attente du démarrage du conteneur... ==="
        sleep 10
          docker rm -f zap-dast || true
          docker run --rm \
          --add-host=host.docker.internal:host-gateway \
          -u 0:0 \
          -v "$WORKSPACE/reports_dast:/zap/wrk" \
          zaproxy/zap-stable zap-baseline.py \
          -t http://host.docker.internal:$APP_PORT_GOOD/ \
          -r zap_report_good.html \
          -w zap_report_good.md \
        -J zap_report_good.json \
         || true
    
        echo "===== Contenu de reports_dast apres ZAP ====="
        ls -al $WORKSPACE/reports_dast || echo "reports_dast introuvable"
        '''
    }
        }
     
        stage('Push Docker Images') {
            steps {
                script {
                    withDockerRegistry(credentialsId: 'docker_hub_token', toolName: 'docker') {
                        sh "docker push $IMAGE_NAME_BAD:$IMAGE_TAG"
                        sh "docker push $IMAGE_NAME_GOOD:$IMAGE_TAG"
                    }
                }
            }
        }
    }
    post {
         always {
             echo "=== Nettoyage des conteneurs ==="
        sh '''
                docker stop $CONTAINER_GOOD 2>/dev/null || true
                docker rm $CONTAINER_GOOD 2>/dev/null || true
                docker stop $CONTAINER_BAD 2>/dev/null || true
                docker rm $CONTAINER_BAD 2>/dev/null || true
                docker stop $CONTAINER_ZAP 2>/dev/null || true
                docker rm $CONTAINER_ZAP 2>/dev/null || true
            '''
            archiveArtifacts artifacts: 'reports/*.html', allowEmptyArchive: true

            publishHTML([
                reportDir: 'reports',
                reportFiles: '''
                    bandit-bad.html,
                    bandit-good.html,
                    trivy-requirements.html,
                    trivy-bad.html,
                    trivy.html,
                    trivy-good.html,
                    trivy-image-bad.html,
                    trivy-image-good.html,
                    trivy-image-bad.html,
                ''',
                reportName: 'Rapports SAST + SCA + IMageDocker ',
                allowMissing: true,
                alwaysLinkToLastBuild: true,
                keepAll: true
            ])
        }
    }
}
