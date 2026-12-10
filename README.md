AI-Powered Resume Analysis 

## Project Overview

 AI-powered Resume Analysis System built using **Python, LangGraph, LangChain, and OpenAI GPT-4o-mini**.

The system analyzes resumes in PDF format and evaluates candidates through multiple stages using Large Language Models (LLMs).

It examines technical and soft skills, work experience, educational background, and overall resume quality. Based on these evaluations, the system generates a final assessment containing a candidate score, suitable job roles, and suggestions for improvement.

The project demonstrates how AI agents and workflow orchestration can be used to automate multi-step document analysis.

## Key Features

- **Resume PDF Extraction:** Extracts text from PDF resumes using PyPDFLoader.
- **Skills Analysis:** Identifies technical skills, soft skills, and skill relevance.
- **Experience Evaluation:** Analyzes work experience, domain relevance, projects, and industry exposure.
- **Education Analysis:** Evaluates educational qualifications and certifications.
- **Resume Quality Assessment:** Checks formatting, clarity, ATS friendliness, and weaknesses.
- **AI-Based Evaluation:** Generates an overall assessment and score out of 10.
- **Career Recommendations:** Suggests suitable job roles and resume improvement strategies.

## Technologies Used

- Python
- LangGraph
- LangChain
- LangChain OpenAI
- OpenAI GPT-4o-mini
- PyPDFLoader
- TypedDict

## Workflow Architecture

The project uses LangGraph to create a structured, multi-stage workflow.

The resume passes through the following nodes:

1. **Skills Analysis:** Extracts and evaluates candidate skills.
2. **Experience Analysis:** Examines work experience and project relevance.
3. **Education Analysis:** Reviews degrees and certifications.
4. **Resume Quality Analysis:** Evaluates formatting, clarity, and ATS compatibility.
5. **Final HR Evaluation:** Combines the analysis results and generates the final report.

### Workflow Diagram

```text
       Resume PDF
            |
            v
      Load Resume
            |
            v
      Skills Analysis
            |
            v
    Experience Analysis
            |
            v
     Education Analysis
            |
            v
   Resume
