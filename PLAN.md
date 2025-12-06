# RedFixer: Vulnerability Assessment & Remediation Platform - Project Plan

## 1. Executive Summary
RedFixer is a specialized security tool designed for RHEL9 environments. It automates the process of assessing systems against specific Red Hat Security Advisories (RHSAs) or CVEs. It goes beyond simple package version checking by offering an AI-driven "Find Hacks" mode to detect indicators of compromise (IoCs) associated with specific vulnerabilities.

## 2. Architecture Overview

The application follows a modern, API-first microservices architecture.

### Components
1.  **Backend API (The Core)**:
    *   **Framework**: Python FastAPI.
    *   **Role**: Orchestrates all logic, handles API requests from Web UI and CLI.
    *   **Integrations**:
        *   **Red Hat Security Data API**: To fetch CVE/RHSA details, affected package versions, and remediation steps.
        *   **SSH Manager**: Manages passwordless connections to target hosts (Jump server model).
        *   **LLM Service**: Interface for AI analysis (OpenAI/Azure/Local LLM) to generate "Script Kiddie" detection signatures.
2.  **Frontend Web UI**:
    *   **Framework**: React + Vite.
    *   **Styling**: Tailwind CSS + Shadcn/UI (for a modern, accessible look).
    *   **Role**: User-friendly dashboard for running scans and viewing reports.
3.  **CLI Tool**:
    *   **Framework**: Python `Typer` or `Click`.
    *   **Role**: Headless operation, automation friendly, consumes the Backend API.
4.  **Target Infrastructure**:
    *   **Jump Server**: The host running RedFixer (RHEL9 or Mac Dev).
    *   **Target Nodes**: RHEL servers accessible via SSH keys.

### Data Flow
1.  **Input**: User provides CVE-ID/RHSA-ID and Hostname(s).
2.  **Intelligence Gathering**: Backend queries Red Hat APIs for vulnerability metadata.
3.  **Assessment (Standard)**:
    *   Backend SSHs into targets.
    *   Collects `rpm -qa` and OS version.
    *   Compares against vulnerability metadata.
4.  **Assessment (Find Hacks Mode)**:
    *   Backend sends CVE details to LLM.
    *   Prompt: "What log entries or file artifacts indicate exploitation of [CVE]?"
    *   LLM returns search patterns (grep, find commands).
    *   Backend executes safe read-only search commands on targets.
5.  **Reporting**: Aggregates results (Vulnerable/Safe, Compromise Indicators, Remediation Commands).

## 3. Technology Stack

| Component | Technology | Justification |
| :--- | :--- | :--- |
| **OS** | RHEL 9 / macOS (Dev) | Requirement compliance. |
| **Language** | Python 3.9+ | Native on RHEL9, excellent library ecosystem. |
| **API Framework** | FastAPI | High performance, auto-generated Swagger docs, async support. |
| **SSH Library** | AsyncSSH or Fabric | Robust remote command execution. |
| **Frontend** | React + Vite | Industry standard, fast, responsive. |
| **UI Library** | Tailwind CSS | Rapid, stylish styling. |
| **Container** | Podman | Native RHEL container engine, daemonless. |
| **LLM Integration** | LangChain | Abstraction layer for switching LLM providers easily. |

## 4. Detailed Feature Specifications

### A. Vulnerability Scanner
*   **Input**: Single Host, Comma-separated list, or File upload (txt/csv).
*   **Logic**:
    *   Fetch OVAL definitions or JSON data from Red Hat.
    *   Parse target system package list.
    *   Version comparison (EVR - Epoch:Version-Release).

### B. "Find Hacks" Mode (AI Powered)
*   **Concept**: Uses Generative AI to bridge the gap between a CVE description and actual forensic artifacts.
*   **Safety**: The system must sanitize LLM-generated commands. It should strictly run *read-only* commands (grep, find, ls, cat) and never execute modification commands without explicit user approval (or at all in this mode).

### C. Remediation Engine
*   **Output**: Generates `yum update` or `dnf install` commands specific to the target's version.
*   **Execution**: Optional "Fix Now" button to apply patches via SSH.

## 5. Deployment Strategy

### Option A: RHEL9 Native (Python Venv)
1.  Install system dependencies: `dnf install python3-pip python3-devel gcc`.
2.  Create venv: `python3 -m venv venv`.
3.  Install requirements: `pip install -r requirements.txt`.
4.  Run via Systemd service.

### Option B: Podman (Containerized)
1.  Build image: `podman build -t redfixer .`
2.  Run container: `podman run -d -v ~/.ssh:/root/.ssh:ro -p 8000:8000 redfixer`.
    *   *Note*: Mounting SSH keys is critical for the jump-server functionality.

### Option C: Mac Mini M4 (Dev)
1.  Standard Python/Node.js setup.
2.  Mock SSH targets or use local VMs/Containers as targets.

## 6. Implementation Roadmap

### Phase 1: Core Backend & CLI
*   [ ] Setup Project Structure.
*   [ ] Implement Red Hat API Client.
*   [ ] Implement SSH Connector.
*   [ ] Build Basic Vulnerability Check Logic.
*   [ ] Create CLI entry point.

### Phase 2: API & LLM Integration
*   [ ] Wrap logic in FastAPI.
*   [ ] Implement "Find Hacks" LLM Prompting.
*   [ ] Secure command execution pipeline.

### Phase 3: Frontend Development
*   [ ] Initialize React project.
*   [ ] Build Dashboard (Host input, CVE input).
*   [ ] Build Results View (Vulnerability status, AI findings).

### Phase 4: Packaging & Polish
*   [ ] Create `Containerfile`.
*   [ ] Write Installation Scripts.
*   [ ] Final Testing on RHEL9.

## 7. Directory Structure
```text
RedFixer/
├── backend/
│   ├── app/
│   │   ├── api/          # API Routes
│   │   ├── core/         # Config, Security
│   │   ├── services/     # SSH, RedHat API, LLM Logic
│   │   └── main.py       # Entry point
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   └── pages/
│   ├── package.json
│   └── vite.config.js
├── cli/
│   └── redfixer_cli.py   # CLI Wrapper
├── deploy/
│   ├── podman-compose.yml
│   └── install.sh
└── README.md
```
