#!/usr/bin/env python3
"""
AgentMesh Extended Demo Script

This script demonstrates the key features of AgentMesh Extended
by running sample workflows and showing the orchestration capabilities.
"""

import asyncio
import os
import sys
import json
from datetime import datetime

# Add the project root to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from agentmesh.core.orchestrator import OrchestrationEngine
from agentmesh.core.state import WorkflowStatus


async def demo_sequential_workflow():
    """Demonstrate sequential workflow pattern."""
    print("\n🔄 Sequential Workflow Demo")
    print("=" * 50)
    
    config = {
        "default_model": "gpt-4",
        "openai_api_key": os.getenv("OPENAI_API_KEY", "demo-key"),
        "timeout_seconds": 60
    }
    
    orchestrator = OrchestrationEngine(config)
    
    workflow_config = {
        "name": "Simple Code Review",
        "description": "Demonstrates sequential agent coordination",
        "agents": [
            {
                "name": "code_analyzer",
                "type": "assistant",
                "role": "Static Code Analyzer",
                "system_message": "You analyze code quality and identify issues.",
                "task": "Analyze the provided code for quality issues"
            },
            {
                "name": "security_reviewer",
                "type": "assistant",
                "role": "Security Expert",
                "system_message": "You review code for security vulnerabilities.",
                "task": "Review code for security vulnerabilities"
            },
            {
                "name": "final_reviewer",
                "type": "assistant",
                "role": "Senior Developer",
                "system_message": "You provide final code review decisions.",
                "task": "Make final review decision based on analysis"
            }
        ]
    }
    
    print(f"Starting workflow: {workflow_config['name']}")
    workflow_id = await orchestrator.start_workflow(workflow_config, "sequential")
    print(f"Workflow ID: {workflow_id}")
    
    # Wait for completion (in demo mode)
    await asyncio.sleep(2)
    
    status = await orchestrator.get_workflow_status(workflow_id)
    print(f"Status: {status.status.value}")
    print(f"Pattern: {status.pattern}")
    
    return workflow_id


async def demo_round_robin_workflow():
    """Demonstrate round-robin workflow pattern."""
    print("\n🔄 Round-Robin Workflow Demo")
    print("=" * 50)
    
    config = {
        "default_model": "gpt-4",
        "openai_api_key": os.getenv("OPENAI_API_KEY", "demo-key"),
        "timeout_seconds": 60
    }
    
    orchestrator = OrchestrationEngine(config)
    
    workflow_config = {
        "name": "Design Review Rounds",
        "description": "Multiple rounds of design feedback",
        "agents": [
            {
                "name": "ux_designer",
                "type": "assistant",
                "role": "UX Designer",
                "system_message": "You provide UX design feedback.",
                "task": "Review design from UX perspective"
            },
            {
                "name": "brand_manager",
                "type": "assistant", 
                "role": "Brand Manager",
                "system_message": "You ensure brand consistency.",
                "task": "Review design for brand compliance"
            }
        ],
        "max_rounds": 3
    }
    
    print(f"Starting workflow: {workflow_config['name']}")
    workflow_id = await orchestrator.start_workflow(workflow_config, "round_robin")
    print(f"Workflow ID: {workflow_id}")
    
    await asyncio.sleep(2)
    
    status = await orchestrator.get_workflow_status(workflow_id)
    print(f"Status: {status.status.value}")
    print(f"Pattern: {status.pattern}")
    
    return workflow_id


async def demo_graph_workflow():
    """Demonstrate graph-based workflow pattern."""
    print("\n🔄 Graph Workflow Demo")
    print("=" * 50)
    
    config = {
        "default_model": "gpt-4",
        "openai_api_key": os.getenv("OPENAI_API_KEY", "demo-key"),
        "timeout_seconds": 60
    }
    
    orchestrator = OrchestrationEngine(config)
    
    workflow_config = {
        "name": "Parallel Development Review",
        "description": "Parallel review with dependency coordination",
        "nodes": [
            {
                "id": "requirements_analyst",
                "name": "Requirements Analyst",
                "type": "assistant",
                "role": "Business Analyst",
                "system_message": "You analyze business requirements.",
                "task": "Analyze project requirements"
            },
            {
                "id": "architect",
                "name": "Solution Architect",
                "type": "assistant",
                "role": "Software Architect",
                "system_message": "You design system architecture.",
                "task": "Design system architecture"
            },
            {
                "id": "developer",
                "name": "Developer",
                "type": "assistant",
                "role": "Software Developer",
                "system_message": "You implement software solutions.",
                "task": "Implement the solution"
            }
        ],
        "edges": [
            {"from": "requirements_analyst", "to": "architect"},
            {"from": "architect", "to": "developer"}
        ]
    }
    
    print(f"Starting workflow: {workflow_config['name']}")
    workflow_id = await orchestrator.start_workflow(workflow_config, "graph")
    print(f"Workflow ID: {workflow_id}")
    
    await asyncio.sleep(2)
    
    status = await orchestrator.get_workflow_status(workflow_id)
    print(f"Status: {status.status.value}")
    print(f"Pattern: {status.pattern}")
    
    return workflow_id


async def demo_swarm_workflow():
    """Demonstrate swarm workflow pattern."""
    print("\n🔄 Swarm Workflow Demo")
    print("=" * 50)
    
    config = {
        "default_model": "gpt-4",
        "openai_api_key": os.getenv("OPENAI_API_KEY", "demo-key"),
        "timeout_seconds": 60
    }
    
    orchestrator = OrchestrationEngine(config)
    
    workflow_config = {
        "name": "Parallel Testing Swarm",
        "description": "Parallel test execution with consensus",
        "agents": [
            {
                "name": "unit_tester",
                "type": "assistant",
                "role": "Unit Test Specialist",
                "system_message": "You run and analyze unit tests.",
                "task": "Execute unit test suite"
            },
            {
                "name": "integration_tester",
                "type": "assistant",
                "role": "Integration Test Specialist", 
                "system_message": "You run integration tests.",
                "task": "Execute integration test suite"
            },
            {
                "name": "performance_tester",
                "type": "assistant",
                "role": "Performance Test Specialist",
                "system_message": "You run performance tests.",
                "task": "Execute performance test suite"
            }
        ],
        "coordination": "consensus"
    }
    
    print(f"Starting workflow: {workflow_config['name']}")
    workflow_id = await orchestrator.start_workflow(workflow_config, "swarm")
    print(f"Workflow ID: {workflow_id}")
    
    await asyncio.sleep(2)
    
    status = await orchestrator.get_workflow_status(workflow_id)
    print(f"Status: {status.status.value}")
    print(f"Pattern: {status.pattern}")
    
    return workflow_id


async def main():
    """Run all demo workflows."""
    print("🚀 AgentMesh Extended Demo")
    print("=" * 50)
    print("This demo showcases the four orchestration patterns:")
    print("1. Sequential - Agents execute one after another")
    print("2. Round-Robin - Agents take turns in multiple rounds") 
    print("3. Graph - Agents execute based on dependencies")
    print("4. Swarm - Agents execute in parallel with coordination")
    print()
    
    workflow_ids = []
    
    try:
        # Demo each pattern
        workflow_ids.append(await demo_sequential_workflow())
        workflow_ids.append(await demo_round_robin_workflow())
        workflow_ids.append(await demo_graph_workflow())
        workflow_ids.append(await demo_swarm_workflow())
        
        print("\n📊 Demo Summary")
        print("=" * 50)
        print(f"Total workflows executed: {len(workflow_ids)}")
        print("Workflow IDs:")
        for i, wf_id in enumerate(workflow_ids, 1):
            print(f"  {i}. {wf_id}")
        
        print("\n✅ Demo completed successfully!")
        print("\nNext steps:")
        print("1. Install dependencies: pip install -r requirements.txt")
        print("2. Set up environment: cp .env.example .env")
        print("3. Start API server: agentmesh server")
        print("4. Try workflow templates: agentmesh template list")
        
    except Exception as e:
        print(f"\n❌ Demo failed: {e}")
        return 1
    
    return 0


if __name__ == "__main__":
    exit_code = asyncio.run(main())
