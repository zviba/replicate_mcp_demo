# CrewAI + MCP Demo

A demonstration of **CrewAI multi-agent research** using **real, publicly available MCP servers**.

## 🌐 MCP Server Used

### [Replicate API](https://api.replicate.com)
- **Purpose**: AI model discovery and inference
- **Features**: Model search, predictions
- **Authentication**: API Token required
- **Free Tier**: Available

## 🚀 Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Run the CrewAI + MCP demo
streamlit run crewai_research_mcp_demo.py
```

## 📁 Files

- `crewai_research_mcp_demo.py` - Main CrewAI + MCP demo app
- `mcp_simple_demo.py` - Simple MCP demo (basic version)
- `requirements.txt` - Dependencies
- `README_MCP_DEMO.md` - This file

## 💡 What It Shows

- **CrewAI Multi-Agent System**: Research team with specialized agents
- **Real MCP servers**: Uses actual, publicly available servers
- **Agent Collaboration**: Data collection, AI analysis, and report writing
- **MCP Integration**: Custom tools that connect to external MCP servers
- **Error handling**: Shows how to handle failures gracefully

## 🔧 How It Works

The demo uses CrewAI agents with custom MCP tools:

### 1. **Data Collection Agent**
- Prepares research context and framework
- Identifies key areas and questions to investigate
- Gathers relevant contextual information

### 2. **AI Research Agent** 
- Uses ReplicateMCPTool to search and use AI models
- Analyzes research data with AI models
- Generates insights and findings

### 3. **Report Writer Agent**
- Synthesizes findings into comprehensive research reports
- Creates professional, actionable reports

### MCP Tool Integration
```python
# Replicate API (with auth)
headers = {"Authorization": f"Bearer {token}"}
requests.get("https://api.replicate.com/v1/models", headers=headers)
requests.post("https://api.replicate.com/v1/predictions", 
              json={"version": version, "input": {"prompt": prompt}}, 
              headers=headers)
```

## 🎯 Perfect For

- **Learning MCP + CrewAI**: Understand how to integrate MCP with multi-agent systems
- **Research Automation**: See how AI agents can collaborate on research tasks
- **Quick demos**: Show MCP integration in presentations
- **Prototyping**: Test MCP concepts with real agents
- **Teaching**: Advanced example for students learning AI agents

## 🔗 Links

- [Replicate API](https://api.replicate.com)
- [CrewAI](https://crewai.com)
- [Model Context Protocol](https://modelcontextprotocol.io)
