pipeline {
    agent any

    environment {
        PYTHON_PATH = 'C:\\Users\\SPeriyasamy\\AppData\\Local\\Programs\\Python\\Python313\\python.exe'
    }

    // Trigger this job after cicd-demo job succeeds
    // NOTE:
    // - If the upstream is a Multibranch Pipeline, use the full job name including branch,
    //   e.g., 'cicd-demo/main' or with folders like 'team/cicd-demo/main'.
    // - Some Jenkins/plugin versions require a hudson.model.Result value for 'threshold'.
    //   If your instance enforces Script Security, you may need to approve the static field
    //   'hudson.model.Result.SUCCESS' in In-process Script Approval.
    triggers {
        upstream(upstreamProjects: 'CICD - Demo/cicd-demo/main', threshold: hudson.model.Result.SUCCESS)
        // Example for multibranch upstream:
        // upstream(upstreamProjects: 'cicd-demo/main', threshold: hudson.model.Result.SUCCESS)
    }

    stages {
        stage('Get Code') {
            steps {
                echo 'Checking out test code from repository...'
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                echo 'Installing Python test dependencies...'
                bat '''
                    "%PYTHON_PATH%" -m pip install --user -r requirements.txt
                '''
            }
        }

        stage('Run Functional Tests') {
            steps {
                echo 'Running functional tests with coverage...'
                catchError(buildResult: 'SUCCESS', stageResult: 'UNSTABLE') {
                    bat """
                        if not exist reports mkdir reports
                        if not exist reports\\html mkdir reports\\html

                        "%PYTHON_PATH%" -m pytest functional_tests.py -v ^
                            --junitxml=reports\\junit.xml ^
                            --cov=mock_app ^
                            --cov-report=xml:reports\\coverage.xml ^
                            --cov-report=html:reports\\html ^
                            --cov-report=term
                    """
                }
            }
        }

        stage('Publish Test Results') {
            steps {
                echo 'Publishing test results and coverage reports...'

                // Publish JUnit test results for graphical display
                junit allowEmptyResults: true, testResults: 'reports/junit.xml'

                // Publish coverage results using Cobertura adapter
                catchError(buildResult: 'SUCCESS', stageResult: 'UNSTABLE') {
                    publishCoverage adapters: [coberturaAdapter('reports/coverage.xml')],
                                    sourceFileResolver: sourceFiles('NEVER_STORE'),
                                    failNoReports: false
                }

                // Publish HTML coverage report
                publishHTML(target: [
                    reportName: 'Test Coverage Report',
                    reportDir: 'reports/html',
                    reportFiles: 'index.html',
                    keepAll: true,
                    alwaysLinkToLastBuild: true,
                    allowMissing: true
                ])
            }
        }

        stage('Archive Artifacts') {
            steps {
                echo 'Archiving test artifacts...'
                archiveArtifacts artifacts: 'functional_tests.py, requirements.txt, reports/junit.xml, reports/coverage.xml',
                                allowEmptyArchive: false
                archiveArtifacts artifacts: 'reports/html/**',
                                allowEmptyArchive: true
                echo 'Artifacts archived successfully!'
            }
        }
    }

    post {
        success {
            echo 'Functional tests completed successfully!'
            echo 'Test results are available in the Jenkins graphs and reports.'
        }
        failure {
            echo 'Functional tests failed. Please check the logs and reports.'
        }
        unstable {
            echo 'Some functional tests failed but build continued.'
        }
        always {
            echo 'Cleaning up...'
            // Cleanup tasks if needed
        }
    }
}
