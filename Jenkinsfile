pipeline {
  agent any

  triggers {
    cron('H 1 * * *')          // timer: once a day around 1 AM
    pollSCM('H/2 * * * *')     // push: check GitHub every 2 minutes
  }

  stages {
    stage('Install') {
      steps {
        bat 'python -m venv venv'
        bat 'venv\\Scripts\\python -m pip install -r requirements.txt'
      }
    }

    stage('Run Tests') {
      steps {
        bat 'if not exist Reports mkdir Reports'
        bat 'venv\\Scripts\\python -m pytest Tests -v --junitxml=Reports/report.xml'
      }
    }
  }

  post {
    always {
      junit allowEmptyResults: true, testResults: 'Reports/report.xml'
      archiveArtifacts artifacts: 'Reports/**, *.log', allowEmptyArchive: true
    }
  }
}
