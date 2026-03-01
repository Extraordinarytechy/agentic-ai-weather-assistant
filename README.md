# Agentic AI Weather Assistant using Amazon Bedrock

## Overview

This project demonstrates an Agentic AI system built using Amazon Bedrock (Claude 4.5 Sonnet) and the National Weather Service (NWS) API.

The assistant dynamically interprets location inputs, generates appropriate API calls, retrieves real-time weather data and produces structured summaries using large language model reasoning.

The system illustrates how LLMs can function as reasoning engines for real-world API orchestration rather than simple text generators.

---

## Architecture

User Input  
→ Claude generates NWS Points API URL  
→ Points API resolves forecast office and grid  
→ Forecast API retrieves raw weather JSON  
→ Claude processes JSON into structured forecast summary  
→ Output delivered via CLI or Web interface  

This workflow demonstrates planning, action execution, sequential API orchestration, and data interpretation.

---

## Agentic Characteristics

### Autonomy
- Generates API URLs dynamically from descriptive input.
- Decides execution sequence (Points → Forecast).
- Produces structured summaries without hardcoded rules.

### Reactivity
- Handles varied input formats (city, ZIP code, descriptive text).
- Adapts to different JSON structures from NWS.
- Manages network failures and parsing errors.

### Proactivity
- Resolves ambiguous location descriptions.
- Identifies key weather insights.
- Presents actionable recommendations.

---

## Technical Stack

- Python 3.7+
- Amazon Bedrock (Claude 4.5 Sonnet)
- boto3 (AWS SDK for Python)
- National Weather Service API
- Streamlit (Web Interface)
- Subprocess (HTTP execution via curl)

---

## Repository Structure

```

app/
core.py      # Shared AI + API orchestration logic
cli.py       # Command-line interface
web.py       # Streamlit web interface

```

---

## Setup

### 1. Configure AWS Credentials

```

aws configure

```

Ensure region is set to:

```

us-west-2

```

Enable access to Claude 4.5 Sonnet in Amazon Bedrock.

---

### 2. Install Dependencies

```

pip install -r requirements.txt

```

---

### 3. Run CLI Version

```

python app/cli.py

```

---

### 4. Run Web Version

```

streamlit run app/web.py

```

---

## Example Execution

Screenshots available in the `docs/` directory.

---

## Learning Outcomes

- LLM-driven API planning
- Sequential API orchestration
- Real-time JSON processing
- Reasoning-based data summarization
- Interface abstraction (CLI vs Web)
- Modular system design

---

