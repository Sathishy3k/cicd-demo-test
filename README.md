# cicd-demo-test

This repository contains automated functional tests for the [cicd-demo](https://github.com/Sathishy3k/cicd-demo) application.

## Overview

This test repository is designed to run functional tests against the cicd-demo application. It includes:
- 10 comprehensive automated functional test cases
- Jenkins pipeline integration
- Test result visualization and reporting
- Coverage analysis

## Test Cases

The repository includes 10 functional test cases covering:

### Greet Function Tests (TC001-TC005)
1. **TC001**: Verify greet function returns a string type
2. **TC002**: Verify greet function defaults to 'World' when no name provided
3. **TC003**: Verify greet function handles special characters in name
4. **TC004**: Verify greet function handles very long names
5. **TC005**: Verify greet function handles Unicode characters

### Add Numbers Function Tests (TC006-TC010)
6. **TC006**: Verify addition of very large positive numbers
7. **TC007**: Verify addition of very large negative numbers
8. **TC008**: Verify decimal precision in floating point addition
9. **TC009**: Verify addition of mixed integer and float types
10. **TC010**: Verify commutative property of addition (a+b = b+a)

## Setup

### Prerequisites
- Python 3.x installed
- Jenkins server configured
- cicd-demo job configured in Jenkins

### Installation

1. Clone this repository:
```bash
git clone https://github.com/Sathishy3k/cicd-demo-test.git
cd cicd-demo-test
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running Tests Locally

### Run all functional tests:
```bash
python -m pytest functional_tests.py -v
```

### Run with coverage:
```bash
python -m pytest functional_tests.py -v \
    --cov=mock_app \
    --cov-report=html \
    --cov-report=term
```

### Run with JUnit XML output:
```bash
python -m pytest functional_tests.py -v \
    --junitxml=reports/junit.xml
```

## Jenkins Integration

### Pipeline Configuration

The Jenkinsfile is configured to:
1. **Automatic Triggering**: Starts automatically after the cicd-demo job succeeds
2. **Install Dependencies**: Installs required Python packages
3. **Run Tests**: Executes all functional tests with coverage
4. **Publish Results**: 
   - JUnit test results (visible in Jenkins graphs)
   - Coverage reports (Cobertura format)
   - HTML coverage reports
5. **Archive Artifacts**: Saves test results and reports

### Viewing Results in Jenkins

After the pipeline runs, you can view:
- **Test Results Graph**: Shows test trends over time on the job page
- **Coverage Graph**: Displays code coverage trends
- **Test Reports**: Detailed test results with pass/fail status
- **Coverage Report**: HTML report showing line-by-line coverage

### Setting Up the Jenkins Job

1. Create a new Pipeline job in Jenkins
2. Configure the job to use this repository
3. The pipeline will automatically trigger when cicd-demo job succeeds
4. Enable the following plugins if not already installed:
   - JUnit Plugin
   - Code Coverage API Plugin
   - HTML Publisher Plugin

## Project Structure

```
cicd-demo-test/
├── functional_tests.py      # 10 functional test cases
├── mock_app/                 # Mock application for testing
│   └── __init__.py          # Application functions (greet, add_numbers)
├── requirements.txt          # Python dependencies
├── Jenkinsfile              # Jenkins pipeline configuration
└── README.md                # This file
```

## Continuous Integration Flow

1. Developer commits code to cicd-demo repository
2. cicd-demo Jenkins job runs and succeeds
3. cicd-demo-test job automatically triggers
4. Functional tests execute against the application
5. Results are published and visualized in Jenkins
6. Team reviews test results and coverage reports

## Reports Generated

- `reports/junit.xml` - JUnit format test results
- `reports/coverage.xml` - Cobertura format coverage data
- `reports/html/` - HTML coverage report with detailed analysis

## Contributing

When adding new test cases:
1. Follow the existing naming convention (test_NNN_description)
2. Include docstrings with test case ID and description
3. Ensure tests are independent and can run in any order
4. Update this README with new test case descriptions
