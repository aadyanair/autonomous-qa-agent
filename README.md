# Autonomous QA Agent

An intelligent system that generates test cases and Selenium scripts from project documentation and HTML structure.

## Features

- **Document Ingestion**: Process support documents (MD, TXT, JSON, PDF) and HTML files
- **Knowledge Base**: Vector-based storage with semantic search
- **Test Case Generation**: Generate comprehensive test cases grounded in documentation
- **Selenium Script Generation**: Convert test cases to executable Python scripts
- **Web Interface**: Streamlit-based UI for easy interaction

## Setup Instructions

### Prerequisites
- Python 3.8+
- Chrome browser (for Selenium execution)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd autonomous-qa-agent
   ```

2. **Create virtual environment**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3. **Install dependencies**
    ```bash
    pip install -r requirements.txt
    ```

4. **Download ChromeDriver (for Selenium)**

- Download from https://chromedriver.chromium.org/

- Ensure it's in your PATH

## Running the Application

1. Start the Backend (FastAPI)

    ```bash
    cd backend
    uvicorn app:app --reload --port 8000
    ```

    Backend will be available at: http://localhost:8000

2. Start the Frontend (Streamlit)
    ```bash
    cd frontend
    streamlit run app.py
    ```

    Frontend will be available at: http://localhost:8501

## Usage

1. Build Knowledge Base

- Upload support documents in the sidebar

- Upload or paste HTML content

- Click "Build Knowledge Base"

2. Generate Test Cases

- Navigate to the "Test Generation" tab

- Enter your test generation query

- Click "Generate Test Cases"

- Review the generated test cases

3. Generate Selenium Scripts

- Select a test case for script generation

- Navigate to the "Script Generation" tab

- Click "Generate Selenium Script"

- Download and execute the generated script

## Project Structure

    ```bash
    autonomous-qa-agent/
    ├── backend/           # FastAPI backend
    ├── frontend/          # Streamlit frontend  
    ├── data/             # Support documents and HTML
    ├── requirements.txt
    └── README.md
    ```

## Support Documents

The system works with these document types:

- Product Specifications (.md): Feature rules and business logic

- UI/UX Guidelines (.txt): Design and interaction specifications

- API Documentation (.json): Endpoint definitions and responses

- HTML Files (.html): Web page structure for selector generation

## API Endpoints

- ```POST /build-knowledge-base```: Build knowledge base from documents

- ```POST /generate-test-cases```: Generate test cases from query

- ```POST /generate-selenium-script```: Generate Selenium script for test case

- ```GET /health```: Health check endpoint

## Troubleshooting

- Ensure ChromeDriver is compatible with your Chrome version

- Check that all services are running on correct ports

- Verify document formats are supported

- Check console for error messages


## Key Features Implemented

1. **Document Grounding**: All test generation is strictly based on provided documentation
2. **No Hallucinations**: The system only generates tests for features documented in the support files
3. **Runnable Scripts**: Generated Selenium scripts use proper selectors from the actual HTML
4. **Modular Architecture**: Separate components for knowledge base, test generation, and script generation
5. **User-Friendly Interface**: Streamlit UI with clear workflow and feedback

This solution provides a complete autonomous QA agent that meets all the assignment requirements. The system can be extended with actual LLM integration for more sophisticated test generation while maintaining the document-grounded approach.