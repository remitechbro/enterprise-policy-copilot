# 🏢 Enterprise Policy & Compliance Copilot

![Python](https://img.shields.io/badge/Python-3.13-blue)
![Azure](https://img.shields.io/badge/Microsoft-Azure_AI-0078D4)
![Streamlit](https://img.shields.io/badge/Streamlit-Application-red)
![RAG](https://img.shields.io/badge/Architecture-RAG-green)
![Azure AI Search](https://img.shields.io/badge/Search-Azure_AI_Search-blue)
![GPT](https://img.shields.io/badge/LLM-GPT--5.1-purple)

An enterprise-focused **Retrieval-Augmented Generation (RAG)** application built with Microsoft Azure AI technologies.

The Enterprise Policy & Compliance Copilot allows employees to ask natural-language questions about approved organisational policies and receive concise, grounded answers backed by retrieved policy documents and source citations.

---

## 📸 Application Preview

![Enterprise Policy & Compliance Copilot](screenshots/enterprise_policy_copilot.png)

### Grounded Answer with Supporting Policy Source

![Enterprise Policy Copilot Source Citation](screenshots/enterprise_policy_copilot_sources.png)

---

# 🎯 Project Goal

Employees often spend significant time searching through policy documents to find answers to common workplace questions.

This project demonstrates how Generative AI and Retrieval-Augmented Generation can provide employees with faster access to approved organisational knowledge while maintaining traceability to the original source documents.

Users can ask questions such as:

- Can I work from another country for a few weeks?
- How much notice should I give for extended annual leave?
- What should I do if I suspect a security incident?

The application searches approved enterprise policies, retrieves the most relevant policy sections and provides a grounded answer using GPT-5.1.

---

# ✨ Key Features

- Retrieval-Augmented Generation (RAG)
- Microsoft Azure AI Search
- Hybrid retrieval
- Vector search
- Keyword search
- GPT-5.1 grounded response generation
- `text-embedding-3-small` embeddings
- Source citations
- Policy metadata
- Retrieval-score display
- Clickable example questions
- Streamlit chat interface
- Conversation history
- Response-time monitoring
- System metrics
- Relevance filtering
- Hallucination guardrails
- Enterprise-focused prompt instructions
- Expandable supporting-source cards

---

# 🏗️ System Architecture

```text
                 ┌─────────────────────────────┐
                 │       Employee Question      │
                 └──────────────┬──────────────┘
                                │
                                ▼
                 ┌─────────────────────────────┐
                 │      Streamlit Interface     │
                 └──────────────┬──────────────┘
                                │
                                ▼
                 ┌─────────────────────────────┐
                 │       Query Embedding        │
                 │  text-embedding-3-small      │
                 └──────────────┬──────────────┘
                                │
                                ▼
                 ┌─────────────────────────────┐
                 │       Azure AI Search        │
                 └───────────┬───────┬─────────┘
                             │       │
                   ┌─────────┘       └─────────┐
                   ▼                           ▼
          ┌────────────────┐          ┌────────────────┐
          │ Vector Search  │          │ Keyword Search │
          └────────┬───────┘          └───────┬────────┘
                   │                          │
                   └────────────┬─────────────┘
                                ▼
                 ┌─────────────────────────────┐
                 │       Hybrid Retrieval      │
                 └──────────────┬──────────────┘
                                │
                                ▼
                 ┌─────────────────────────────┐
                 │ Relevant Policy Documents   │
                 │        / Chunks              │
                 └──────────────┬──────────────┘
                                │
                                ▼
                 ┌─────────────────────────────┐
                 │           GPT-5.1            │
                 │    Grounded Generation       │
                 └──────────────┬──────────────┘
                                │
                                ▼
                 ┌─────────────────────────────┐
                 │ Grounded Answer + Citations │
                 │ + Policy Source Metadata    │
                 └─────────────────────────────┘
```

---

# 🧠 How the RAG Pipeline Works

## 1. Policy Document Ingestion

Enterprise policy documents are stored in the project's approved policy knowledge base.

Example policy documents include:

- Employee Handbook
- Remote Work Policy
- Annual Leave Policy
- Information Security Policy
- Data Protection Policy
- Expense & Travel Policy
- Code of Conduct
- Workplace Safety Policy

---

## 2. Metadata Extraction

Each policy document contains metadata such as:

```text
Document title
Document ID
Version
Owner
Source filename
Section title
```

This metadata is preserved throughout the RAG pipeline and returned with citations.

---

## 3. Document Chunking

Large policy documents are split into smaller, meaningful sections.

For example:

```text
Remote Work Policy
    ├── Purpose
    ├── Regular Remote Work
    ├── Temporary Work From Another Country
    ├── Security
    └── Equipment
```

The current knowledge base contains:

```text
Policy Documents: 8
Indexed Chunks:   46
```

---

## 4. Embedding Generation

Each policy chunk is converted into a numerical vector representation using:

```text
text-embedding-3-small
```

Embeddings allow the system to identify policy sections that are semantically related to an employee's question.

---

## 5. Azure AI Search Index

The chunks, embeddings and metadata are uploaded to an Azure AI Search index.

Current index:

```text
policy-index
```

Azure AI Search provides the retrieval layer for the application.

---

## 6. Hybrid Search

The application combines:

```text
Vector Search
      +
Keyword Search
      =
Hybrid Search
```

Vector search identifies semantically similar content.

Keyword search identifies exact or closely related terminology.

Combining both approaches improves retrieval quality.

---

## 7. Grounded Generation

The most relevant policy chunks are passed to GPT-5.1.

The model receives strict instructions to:

- Use only information from the supplied policy context.
- Avoid inventing policies or procedures.
- Avoid unsupported exceptions.
- Cite policy sources.
- State when insufficient information is available.
- Prefer the most relevant evidence.
- Keep answers concise and employee-friendly.

---

## 8. Source Citations

Each generated answer can include references such as:

```text
[Source 1]
```

Users can expand the supporting-source section to inspect:

```text
Document title
Section
Document ID
Version
Source filename
Retrieval score
```

This increases transparency and makes answers easier to verify.

---

# 💬 Example Query

### Employee Question

```text
Can I work from another country for a few weeks?
```

### Example Grounded Response

The assistant identifies the relevant Remote Work Policy and explains that temporary international remote work is possible subject to specific conditions.

The retrieved policy indicates that:

- Written approval is required from the employee's manager and Human Resources.
- Temporary international remote work is normally limited to 20 working days within a calendar year.
- Approval may depend on tax, immigration, information-security, employment and regulatory considerations.

### Supporting Source

```text
Document: Remote Work Policy
Section: Temporary Work From Another Country
Document ID: HR-RW-002
Version: 3.0
Source File: 02_remote_work_policy.md
```

---

# 💬 Example Query 2

### Employee Question

```text
How much notice should I give for extended leave?
```

### Grounded Response

```text
For extended annual leave of more than 10 consecutive working
days, you should normally provide at least four weeks' notice.
[Source 1]
```

### Supporting Source

```text
Document: Annual Leave Policy
Section: Extended Leave
Document ID: HR-AL-003
Version: 2.4
Source File: 03_annual_leave_policy.md
```

---

# 🖥️ Streamlit User Interface

The Streamlit application provides:

- Chat-style employee questions
- Clickable example questions
- Grounded AI responses
- Expandable source citations
- Policy metadata
- Retrieval scores
- Response timing
- System status
- Knowledge-base statistics
- Architecture information
- Conversation history
- Clear-conversation functionality

---

# 📊 System Metrics

The application includes lightweight RAG observability.

The sidebar tracks:

```text
Last Response Time
Sources Used
Retrieval Mode
Query Status
```

Example:

```text
Last Response Time: 5.15 seconds
Sources Used:       1
Retrieval Mode:     Hybrid
Query Status:       Success
```

These metrics provide visibility into application performance and retrieval behaviour.

---

# 🛠️ Technology Stack

## Generative AI

- Microsoft Foundry
- Azure OpenAI
- GPT-5.1
- `text-embedding-3-small`

## Retrieval

- Azure AI Search
- Hybrid Search
- Vector Search
- Keyword Search

## Application

- Python
- Streamlit

## Development

- Visual Studio Code
- Git
- GitHub
- Python virtual environments

---

# 📁 Project Structure

```text
enterprise-policy-copilot/
│
├── app.py
├── README.md
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
│
├── app/
│
├── data/
│   │
│   ├── raw/
│   │   └── policies/
│   │       ├── 01_employee_handbook.md
│   │       ├── 02_remote_work_policy.md
│   │       ├── 03_annual_leave_policy.md
│   │       ├── 04_information_security_policy.md
│   │       ├── 05_data_protection_policy.md
│   │       ├── 06_expense_travel_policy.md
│   │       ├── 07_code_of_conduct.md
│   │       └── 08_workplace_safety_policy.md
│   │
│   ├── processed/
│   │   ├── policy_chunks.jsonl
│   │   └── policy_chunks_with_embeddings.jsonl
│   │
│   └── evaluation/
│
├── docs/
│
├── screenshots/
│   ├── enterprise_policy_copilot.png
│   └── enterprise_policy_copilot_sources.png
│
├── scripts/
│   ├── generate_policy_docs.py
│   ├── export_chunks.py
│   ├── generate_embeddings.py
│   ├── create_search_index.py
│   ├── test_embedding_connection.py
│   ├── test_vector_search.py
│   ├── test_hybrid_search.py
│   └── test_rag.py
│
├── src/
│   ├── config/
│   ├── ingestion/
│   ├── retrieval/
│   ├── generation/
│   ├── evaluation/
│   └── utils/
│
└── tests/
    ├── test_dataset_loader.py
    ├── test_document_loader.py
    └── test_chunker.py
```

---

# ⚙️ Local Setup

## 1. Clone the Repository

```bash
git clone <YOUR-GITHUB-REPOSITORY-URL>
cd enterprise-policy-copilot
```

---

## 2. Create a Python Virtual Environment

For macOS:

```bash
python3 -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

---

## 3. Install Dependencies

```bash
python3 -m pip install -r requirements.txt
```

---

# 🔐 Environment Configuration

Create a `.env` file in the project root.

Example:

```env
AZURE_OPENAI_ENDPOINT=
AZURE_OPENAI_API_KEY=

AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.1
AZURE_OPENAI_EMBEDDING_DEPLOYMENT=text-embedding-3-small

AZURE_SEARCH_ENDPOINT=
AZURE_SEARCH_API_KEY=
AZURE_SEARCH_INDEX_NAME=policy-index
```

## Important

Never upload your real `.env` file to GitHub.

Your `.gitignore` should contain:

```text
.env
.venv/
__pycache__/
*.pyc
.DS_Store
```

API keys and credentials must remain private.

---

# ▶️ Running the Application

Start the Streamlit application with:

```bash
python3 -m streamlit run app.py
```

Then open:

```text
http://localhost:8501
```

in your browser.

---

# 🧪 Testing

Several components of the application can be tested independently.

### Dataset loader

```bash
python3 -m pytest tests/test_dataset_loader.py -v
```

### Document loader

```bash
python3 -m pytest tests/test_document_loader.py -v
```

### Chunking

```bash
python3 -m pytest tests/test_chunker.py -v
```

### Embedding connection

```bash
python3 -m scripts.test_embedding_connection
```

### Vector search

```bash
python3 -m scripts.test_vector_search
```

### Hybrid search

```bash
python3 -m scripts.test_hybrid_search
```

### Full RAG pipeline

```bash
python3 -m scripts.test_rag
```

---

# 🛡️ Hallucination Mitigation

The application uses several controls to reduce unsupported AI responses.

GPT-5.1 is instructed to:

1. Use only retrieved enterprise-policy context.
2. Answer only the employee's actual question.
3. Avoid unrelated policies.
4. Avoid inventing limits, approvals or procedures.
5. State clearly when sufficient information is unavailable.
6. Include important conditions and restrictions.
7. Cite supporting policy sources.
8. Prefer the strongest retrieved evidence.

This makes the solution more suitable for enterprise knowledge-assistant use cases.

---

# 🔒 Security Considerations

The project demonstrates several security principles:

- Credentials are stored using environment variables.
- Azure keys are not hardcoded into Python files.
- `.env` is excluded from Git.
- Responses are grounded in approved documents.
- Source citations provide traceability.
- Retrieved metadata allows policy-version verification.
- Critical decisions should still be verified against official company documentation.

---

# ⚡ Performance

Local testing produced typical end-to-end response times of approximately:

```text
4–6 seconds
```

A complete request involves:

```text
Question
   ↓
Query embedding
   ↓
Azure AI Search
   ↓
Hybrid retrieval
   ↓
Context construction
   ↓
GPT-5.1 generation
   ↓
Source extraction
   ↓
Streamlit response
```

Actual latency depends on Azure service performance, network conditions and model response time.

---

# 📈 Future Improvements

Potential production-level extensions include:

- Microsoft Entra ID authentication
- Role-Based Access Control
- Department-specific policy permissions
- Azure App Service deployment
- Azure Container Apps
- Docker deployment
- Document upload functionality
- Automatic document re-indexing
- Policy version comparison
- Semantic reranking
- User-feedback collection
- Azure Application Insights
- RAG evaluation dashboards
- Audit logging
- Query analytics
- Prompt-injection protection
- Multilingual enterprise policies
- Microsoft Teams integration
- SharePoint document integration

---

# 🌍 Potential Enterprise Use Cases

The architecture can be adapted for:

- HR policy assistants
- Compliance copilots
- Legal knowledge assistants
- IT support copilots
- Financial procedure assistants
- Employee onboarding assistants
- Manufacturing SOP assistants
- Healthcare policy assistants
- Corporate knowledge assistants
- Internal help desks

---

# 🎓 Skills Demonstrated

This project demonstrates practical knowledge of:

### Generative AI

- Large Language Models
- GPT integration
- Prompt engineering
- Grounded generation
- Hallucination mitigation

### Retrieval-Augmented Generation

- Document ingestion
- Document chunking
- Embeddings
- Vector retrieval
- Keyword retrieval
- Hybrid retrieval
- Context construction
- Citation generation

### Microsoft Azure

- Microsoft Foundry
- Azure OpenAI
- Azure AI Search
- Azure model deployments
- Azure API integration

### Software Engineering

- Python
- Streamlit
- Modular application architecture
- Environment-variable management
- Exception handling
- Testing
- Git/GitHub
- Observability

---

# 💼 Portfolio Value

This project demonstrates the ability to design and implement an end-to-end enterprise Generative AI application rather than only calling an LLM API.

It covers the complete RAG lifecycle:

```text
Documents
   ↓
Ingestion
   ↓
Chunking
   ↓
Embeddings
   ↓
Vector Index
   ↓
Hybrid Retrieval
   ↓
Prompt Construction
   ↓
LLM Generation
   ↓
Grounded Answer
   ↓
Citations
   ↓
User Interface
   ↓
System Metrics
```

---

# ⚠️ Disclaimer

This application is a portfolio and educational demonstration.

The enterprise policy documents used by the application are demonstration data and should not be interpreted as official organisational policies.

Generated answers should be verified against official company documentation before being used for critical business, legal, HR or compliance decisions.

---

# 👨‍💻 Author

**Remi Taiwo**

Computer Science / AI Applications  
Data Science & Artificial Intelligence  
AI/ML Engineering | Generative AI | Retrieval-Augmented Generation | Microsoft Azure

---

## ⭐ Project Summary

**Enterprise Policy & Compliance Copilot** demonstrates an end-to-end Azure-based RAG architecture that combines:

**GPT-5.1 + Azure AI Search + text-embedding-3-small + Hybrid Retrieval + Python + Streamlit**

to provide employees with grounded, transparent and source-backed answers from approved enterprise policy documents.