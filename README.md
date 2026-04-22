# Agentic AI Security Triage Bot

An intelligent SOC automation agent built with **Python**, **LangChain**, and **Anthropic's Claude 3.5**. It automates the initial triage of Microsoft Sentinel incidents by enriching them with Active Directory data.

## 🚀 Features
- **Sentinel Ingestion**: Automatically fetches latest security incidents.
- **Identity Enrichment**: Queries AD/Entra ID to identify high-risk users.
- **Auto-Drafting**: Generates professional incident summaries and remediation steps.
- **Stateful Memory**: Remembers context across multi-step investigations.

## 🛠️ Setup
1. Clone the repo: `git clone https://github.com/yourusername/agentic-security-triage.git`
2. Install dependencies: `pip install -r requirements.txt`
3. Create a `.env` file with your credentials:
   ```env
   ANTHROPIC_API_KEY=your_key_here
   SENTINEL_WORKSPACE_ID=your_id
   AZURE_TENANT_ID=your_tenant_id