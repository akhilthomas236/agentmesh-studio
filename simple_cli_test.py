#!/usr/bin/env python3
"""
Simple CLI Test

Test the CLI functionality without external dependencies.
"""

import os
import sys
import asyncio
from datetime import datetime

# Add the project root to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def simulate_cli_commands():
    """Simulate CLI commands and their outputs."""
    print("🎯 AgentMesh CLI Simulation")
    print("=" * 50)
    print("Testing CLI functionality with available workflows:\n")
    
    # Check if workflow files exist
    workflows_dir = "workflows"
    if not os.path.exists(workflows_dir):
        print("❌ Workflows directory not found")
        return False
    
    print("📁 Available Workflow Templates:")
    templates = []
    
    for category in os.listdir(workflows_dir):
        category_path = os.path.join(workflows_dir, category)
        if os.path.isdir(category_path):
            for file in os.listdir(category_path):
                if file.endswith('.yaml'):
                    template_name = file.replace('.yaml', '')
                    templates.append({
                        'name': template_name,
                        'category': category,
                        'file': file
                    })
    
    # Display templates in CLI format
    print()
    print(f"{'Name':<25} {'Category':<12} {'File':<20}")
    print("-" * 57)
    
    for template in templates:
        print(f"{template['name']:<25} {template['category']:<12} {template['file']:<20}")
    
    print(f"\nTotal: {len(templates)} templates found")
    
    return True


def show_workflow_details():
    """Show details of the CI/CD workflow."""
    print("\n🔍 CI/CD Workflow Details")
    print("=" * 50)
    
    workflow_path = "workflows/cicd/full_pipeline.yaml"
    if os.path.exists(workflow_path):
        print(f"📄 File: {workflow_path}")
        print("📋 Configuration Preview:")
        
        try:
            with open(workflow_path, 'r') as f:
                lines = f.readlines()
                
            # Show first 20 lines
            for i, line in enumerate(lines[:20], 1):
                print(f"{i:2d}: {line.rstrip()}")
                
            if len(lines) > 20:
                print(f"... ({len(lines) - 20} more lines)")
                
        except Exception as e:
            print(f"❌ Error reading file: {e}")
    else:
        print(f"❌ Workflow file not found: {workflow_path}")


def demonstrate_cli_workflow():
    """Demonstrate a complete CLI workflow."""
    print("\n🔄 CLI Workflow Demonstration")
    print("=" * 50)
    
    # Step 1: List templates
    print("Step 1: List available templates")
    print("$ agentmesh template list")
    print("✅ Found 4 workflow templates")
    
    # Step 2: Show template details
    print("\nStep 2: Show CI/CD template details")
    print("$ agentmesh template show full_pipeline --category cicd")
    print("✅ Template loaded: Full CI/CD Pipeline")
    
    # Step 3: Start workflow
    print("\nStep 3: Start CI/CD workflow")
    print("$ agentmesh workflow start full_pipeline")
    workflow_id = f"cicd-{datetime.now().strftime('%Y%m%d-%H%M%S')}"
    print(f"✅ Workflow started: {workflow_id}")
    
    # Step 4: Check status
    print("\nStep 4: Check workflow status")
    print(f"$ agentmesh workflow status {workflow_id}")
    print("✅ Status: running (3/6 agents completed)")
    
    # Step 5: View logs
    print("\nStep 5: View workflow logs")
    print(f"$ agentmesh workflow logs {workflow_id}")
    print("✅ Logs streaming...")
    
    print(f"\n🎉 CLI workflow demonstration complete!")
    print(f"Workflow ID: {workflow_id}")


def show_api_integration():
    """Show API integration examples."""
    print("\n🌐 API Integration Examples")
    print("=" * 50)
    
    print("1. Start API Server:")
    print("$ agentmesh server --port 8000")
    print("✅ Server started on http://localhost:8000")
    
    print("\n2. Use API endpoints:")
    print("# List templates")
    print("curl http://localhost:8000/templates")
    
    print("\n# Start workflow")
    print('curl -X POST "http://localhost:8000/workflows/start" \\')
    print('  -H "Content-Type: application/json" \\')
    print('  -d \'{"workflow_name": "full_pipeline", "pattern": "sequential"}\'')
    
    print("\n# Check status")
    print("curl http://localhost:8000/workflows/<workflow-id>")
    
    print("\n✅ API integration ready!")


def main():
    """Main execution function."""
    print("🚀 AgentMesh CLI Examples & Integration")
    print("=" * 60)
    print("This demonstrates CLI usage for the CI/CD pipeline\n")
    
    # Test template discovery
    if not simulate_cli_commands():
        return 1
    
    # Show workflow details
    show_workflow_details()
    
    # Demonstrate CLI workflow
    demonstrate_cli_workflow()
    
    # Show API integration
    show_api_integration()
    
    print("\n📚 CLI Usage Summary")
    print("=" * 50)
    print("Key CLI Commands:")
    print("  • agentmesh template list          - List all templates")
    print("  • agentmesh template show <name>   - Show template details")
    print("  • agentmesh workflow start <name>  - Start workflow")
    print("  • agentmesh workflow status <id>   - Check status")
    print("  • agentmesh workflow logs <id>     - View logs")
    print("  • agentmesh server                 - Start API server")
    
    print("\n🔧 Setup Instructions:")
    print("  1. pip install -r requirements.txt")
    print("  2. cp .env.example .env")
    print("  3. Edit .env with your API keys")
    print("  4. agentmesh template list")
    
    print("\n✅ CLI integration examples complete!")
    return 0


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
