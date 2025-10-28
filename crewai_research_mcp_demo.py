#!/usr/bin/env python3
"""
CrewAI Research Assistant + Public MCP Demo

- Uses multiple public MCP servers for different research tasks
- Shows CrewAI agents collaborating with different MCP tools
- Demonstrates real-world MCP integration patterns
"""

import streamlit as st
import requests
import json
from typing import Dict, Any, List
from datetime import datetime

try:
    from crewai import Agent, Task, Crew, Process
    from crewai.tools import BaseTool
    CREWAI_AVAILABLE = True
except Exception:
    CREWAI_AVAILABLE = False
    # Fallback BaseTool class if CrewAI is not available
    class BaseTool:
        def __init__(self):
            self.name = "base_tool"
            self.description = "Base tool class"

st.set_page_config(page_title="CrewAI Research + MCP", page_icon="🔬", layout="wide")

st.title("🔬 CrewAI Research Assistant + Public MCP Demo")
st.markdown("Multi-agent research team using different public MCP servers for various tasks.")

# Available MCP servers
MCP_SERVERS = {
    "replicate": {
        "name": "Replicate MCP",
        "url": "https://api.replicate.com",
        "description": "AI model discovery and inference",
        "tools": ["search_models", "create_predictions"],
        "auth_required": True
    }
}

# Sidebar
with st.sidebar:
    st.header("🌐 Available MCP Servers")
    for server_id, server in MCP_SERVERS.items():
        st.markdown(f"**{server['name']}**")
        st.markdown(f"*{server['description']}*")
        st.markdown(f"Tools: {', '.join(server['tools'])}")
        st.markdown(f"Auth: {'Required' if server['auth_required'] else 'None'}")
        st.markdown("---")
    
    # API Token input
    replicate_token = st.text_input(
        "Replicate API Token",
        type="password",
        help="Get from https://replicate.com/account/api-tokens"
    )

# MCP Tool Classes
class ReplicateMCPTool(BaseTool):
    api_token: str
    
    def __init__(self, api_token: str):
        super().__init__(
            name="replicate_mcp",
            description="Search AI models and create predictions using Replicate MCP",
            api_token=api_token
        )
    
    def _run(self, action: str, query: str = "", version: str = "", prompt: str = "") -> str:
        if not self.api_token:
            return json.dumps({"error": "API token required"})
        
        try:
            headers = {"Authorization": f"Bearer {self.api_token}"}
            
            if action == "search_models":
                response = requests.get(
                    "https://api.replicate.com/v1/models",
                    headers=headers,
                    params={"query": query},
                    timeout=30
                )
            elif action == "create_predictions":
                response = requests.post(
                    "https://api.replicate.com/v1/predictions",
                    headers=headers,
                    json={
                        "version": version,
                        "input": {"prompt": prompt}
                    },
                    timeout=60
                )
            else:
                return json.dumps({"error": f"Unknown action: {action}"})
            
            if response.status_code == 200:
                return json.dumps({"success": True, "data": response.json()})
            else:
                return json.dumps({"success": False, "error": f"HTTP {response.status_code}"})
                
        except Exception as e:
            return json.dumps({"success": False, "error": str(e)})



# Main interface
st.header("🔬 Research Task Configuration")

research_topic = st.text_input(
    "Research Topic",
    value="AI model capabilities and applications",
    help="Enter a topic for the research team to investigate"
)

if st.button("🚀 Start Research", type="primary"):
    if not replicate_token:
        st.error("Please enter your Replicate API token in the sidebar")
        st.stop()
    
    if not CREWAI_AVAILABLE:
        st.error("CrewAI not installed. Please install: pip install crewai langchain langchain-openai")
        st.stop()
    
    # Create tools
    replicate_tool = ReplicateMCPTool(replicate_token)
    
    # Create research agents
    data_collector = Agent(
        role="Data Collection Specialist",
        goal="Gather relevant data for research",
        backstory="Expert in data collection and research preparation",
        tools=[],
        verbose=True,
        allow_delegation=False
    )
    
    ai_researcher = Agent(
        role="AI Research Analyst", 
        goal="Use AI models to analyze research data and generate insights",
        backstory="Specialist in using AI models for research analysis and content generation",
        tools=[replicate_tool],
        verbose=True,
        allow_delegation=False
    )
    
    report_writer = Agent(
        role="Research Report Writer",
        goal="Synthesize findings into comprehensive research reports",
        backstory="Expert in writing clear, comprehensive research reports",
        tools=[],
        verbose=True,
        allow_delegation=False
    )
    
    # Create tasks
    data_task = Task(
        description=f"""
        Prepare research context for: {research_topic}
        
        1. Gather relevant contextual information about the research topic
        2. Identify key areas and questions to investigate
        3. Prepare research framework and methodology
        
        Focus on creating a solid foundation for understanding {research_topic}
        """,
        expected_output="Research context and framework with key areas identified for investigation",
        agent=data_collector
    )
    
    analysis_task = Task(
        description=f"""
        Analyze the collected data using AI models for: {research_topic}
        
        1. Search for relevant AI models that could help with this research
        2. Use appropriate models to analyze the data
        3. Generate insights and findings
        
        Provide specific analysis and recommendations based on the data.
        """,
        expected_output="AI-powered analysis with insights and recommendations",
        agent=ai_researcher,
        context=[data_task]
    )
    
    report_task = Task(
        description=f"""
        Write a comprehensive research report on: {research_topic}
        
        Include:
        1. Executive summary
        2. Research context and framework
        3. AI analysis results
        4. Key insights and recommendations
        5. Methodology and data sources
        
        Make it professional and actionable.
        """,
        expected_output="Complete research report with all findings and recommendations",
        agent=report_writer,
        context=[data_task, analysis_task]
    )
    
    # Create and run crew
    crew = Crew(
        agents=[data_collector, ai_researcher, report_writer],
        tasks=[data_task, analysis_task, report_task],
        process=Process.sequential,
        verbose=True
    )
    
    with st.spinner("🔬 Research team working..."):
        result = crew.kickoff()
    
    # Display results
    st.header("📊 Research Results")
    st.markdown("---")
    st.write(str(result))
    
    # Download report
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"research_report_{timestamp}.txt"
    
    st.download_button(
        label="📥 Download Research Report",
        data=str(result),
        file_name=filename,
        mime="text/plain"
    )

st.markdown("---")
st.caption("**CrewAI Research Assistant** | Uses Replicate MCP for AI model discovery and inference")
