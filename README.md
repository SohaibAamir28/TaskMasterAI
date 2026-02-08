# TaskMasterAI
> **Global AI Hackathon Submission: OpenAI "Superhuman AI Chief of Staff" Track**

<div align="center">

[![Superhuman Chief of Staff](https://img.shields.io/badge/💬_Superhuman-Chief_of_Staff-059669?style=flat-square&labelColor=1a1a1a&color=059669)](HACKATHON_SUBMISSION/README.md)
[![Hackathon](https://img.shields.io/badge/Global_AI-Hackathon_Submission-FF4500?style=flat-square&labelColor=1a1a1a&color=FF4500)](HACKATHON_SUBMISSION/README.md)
[![Google Cloud](https://img.shields.io/badge/Google_Cloud-GKE-4285F4?style=flat-square&logo=google-cloud&logoColor=white&labelColor=1a1a1a)](http://34.93.106.63)
[![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o-412991?style=flat-square&logo=openai&logoColor=white&labelColor=1a1a1a)](https://openai.com/)

</div>

**An Organizational Intelligence System that maps information flow, detects conflicts, and aligns teams.**
*Not just a todo list. A living knowledge graph.*

## 🚀 Project Overview

**[🏆 READ THE FULL HACKATHON SUBMISSION HERE](HACKATHON_SUBMISSION/README.md)**

This repository houses the source code for our **TaskMasterAI**, built for the Global AI Hackathon.
It evolves the concept of a "Todo List" into an "Organizational Operating System", integrating advanced AI task management, real-time collaboration, and cloud-native infrastructure.

## 🔗 Quick Links

| Resource | Link | Status |
|----------|------|--------|
| **Local App** | [http://localhost:3000](http://localhost:3000) | 🟢 Online |
| **GitHub Repository** | [SohaibAamir28/TaskMasterAI](https://github.com/SohaibAamir28/TaskMasterAI) | 🟢 Public |
| **Backend API (Local)** | [http://localhost:8000](http://localhost:8000) | 🟢 Online |
| **API Documentation** | [http://localhost:8000/docs](http://localhost:8000/docs) | 🟢 Swagger |
| **Production Demo** | [http://34.93.106.63](http://34.93.106.63) | 🚀 Live on GKE |

## 🛠️ Technology Stack

### **Frontend**
- Next.js 16.1.1 (App Router, React 19.2.3, TypeScript 5.7.2)
- Tailwind CSS 3.4.17, Better Auth 1.4.10
- OpenAI ChatKit React, Self-hosted fonts

### **Backend**
- FastAPI (Python 3.13), SQLModel ORM
- JWT Authentication, Bcrypt password hashing
- OpenAI GPT-4o integration, MCP tools

### **Infrastructure & DevOps**
- **Container Orchestration**: Kubernetes 1.31 (Minikube + GKE)
- **Cloud Platform**: Google Cloud (asia-south1)
- **Event Streaming**: Apache Kafka
- **Service Mesh**: Dapr (Pub/Sub, State Store, Jobs, Secrets)

## ✨ Unified Features

- 🤖 **AI Chatbot Fully Functional** - Integrated with OpenAI GPT-4o and MCP tools.
- 📅 **Smart Task Management** - Recurring tasks, due dates, and reminders.
- 🏷️ **Advanced Organization** - Task priorities, tags, and categories.
- 🔍 **Powerful Search** - Global search with advanced filtering.
- ☁️ **Cloud-Native Architecture** - Event-driven system with Kafka and Dapr.

## 📂 Repository Structure

```
TaskMasterAI/
├── backend/              # FastAPI Backend
│   ├── src/              # Application Source
│   ├── migrations/       # Database migrations
│   └── pyproject.toml    # Dependencies
├── frontend/             # Next.js 16 Frontend
│   ├── app/              # App Router Pages
│   ├── components/       # UI Components
│   └── package.json      # Dependencies
├── specs/                # Specification Documents
│   ├── web-app/          # Web Application Specs
│   ├── chatbot/          # AI Chatbot Specs
│   ├── kubernetes/       # Deployment Specs
│   └── cloud/            # Scaling Specs
└── constitution.md       # Project Principles
```

## 🛠️ Getting Started

### 1. Prerequisites
- Node.js 20+
- Python 3.13+
- Docker & Docker Compose
- OpenAI API Key

### 2. Local Setup
```bash
# Clone the repository
git clone https://github.com/SohaibAamir28/TaskMasterAI.git
cd TaskMasterAI

# Start the system
docker-compose up --build
```

Access the dashboard at `http://localhost:3000`.

---
*Built with ❤️ for the Global AI Hackathon*
