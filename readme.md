# AI Meeting Insight Agent

## Overview

AI Meeting Insight Agent is an Azure AI Foundry Agent application that analyzes meeting notes and generates structured insights. The project is built using Azure Functions and Azure AI Foundry Agent Service.

The application accepts meeting notes, sends them to a Foundry Agent, and returns:

* Meeting Summary
* Action Items
* Risks
* Blockers
* Dependencies

The results are displayed in the terminal and saved as a JSON file.

---

## Technologies Used

* Azure AI Foundry
* Azure AI Foundry Agent
* Azure Functions
* Azure Identity
* Python
* OpenAI SDK

---

## Project Structure

```
Meeting-Insight-Agent/
│
├── function_app.py
├── agent.py
├── main.py
├── host.json
├── local.settings.json
├── requirements.txt
├── .env
├── README.md
├── .gitignore
│
└── outputs/
      result.json
```

---

## Setup

### 1. Clone the repository

```bash
git clone <repository-url>
cd Meeting-Insight-Agent
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it.

Windows

```bash
.venv\Scripts\activate
```

Linux/Mac

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file.

```
PROJECT_ENDPOINT=<your-foundry-project-endpoint>
AGENT_NAME=Meet-Insight-Agent
```

Authenticate with Azure.

```bash
az login
```

---

## Running the Project

### Start Azure Functions

```bash
func start
```

Open another terminal.

Run

```bash
python main.py
```

Enter meeting notes when prompted.

Example

```
Sprint Planning Meeting.

Yogendra completed the AI module.

Rohan will deploy Azure Function by Friday.

Testing begins Monday.

Azure quota is blocking deployment.
```

---

## Sample Output
![alt text](image.png)
---

## Features

* Azure AI Foundry Agent Integration
* Azure Functions HTTP Trigger
* Structured JSON Response
* Meeting Summary
* Action Item Extraction
* Risk Detection
* Blocker Detection
* Dependency Detection
* JSON Export
* Logging
* Error Handling

---

## Future Improvements

* Upload meeting notes from PDF or DOCX
* Store results in Azure Blob Storage
* Application Insights telemetry
* Meeting history database
* Web-based interface using Streamlit or React

---

## Author

Yogendra Singh
