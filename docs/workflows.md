# Workflow Configuration Guide

## Overview

AgentMesh Extended workflows are defined using YAML configuration files that specify agents, their roles, tasks, and coordination patterns. This guide explains how to create and customize workflow configurations.

## Workflow Structure

### Basic Structure

```yaml
name: "Workflow Name"
description: "Workflow description"
pattern: "sequential|round_robin|graph|swarm"

agents:
  - name: "agent_name"
    type: "assistant|user_proxy"
    role: "Agent Role"
    system_message: "Agent instructions"
    task: "Specific task description"
    tools: []

config:
  max_rounds: 1
  timeout_seconds: 300
```

## Orchestration Patterns

### Sequential Pattern

Agents execute one after another, with each agent receiving context from previous agents.

```yaml
pattern: "sequential"
agents:
  - name: "analyzer"
    task: "Analyze requirements"
  - name: "designer" 
    task: "Create design"
  - name: "implementer"
    task: "Implement solution"
```

### Round-Robin Pattern

Agents take turns in multiple rounds, with shared context updated each round.

```yaml
pattern: "round_robin"
config:
  max_rounds: 3

agents:
  - name: "reviewer_1"
    task: "Review from perspective 1"
  - name: "reviewer_2" 
    task: "Review from perspective 2"
```

### Graph Pattern

Agents execute based on dependency relationships defined in edges.

```yaml
pattern: "graph"

nodes:
  - id: "node_1"
    name: "Initial Agent"
    task: "Start the process"
  - id: "node_2"
    name: "Dependent Agent"
    task: "Process results"

edges:
  - from: "node_1"
    to: "node_2"
```

### Swarm Pattern

Agents execute in parallel with optional coordination strategies.

```yaml
pattern: "swarm"
config:
  coordination: "parallel|consensus"

agents:
  - name: "worker_1"
    task: "Parallel task 1"
  - name: "worker_2"
    task: "Parallel task 2"
```

## Agent Configuration

### Agent Types

#### Assistant Agent
```yaml
- name: "assistant_agent"
  type: "assistant"
  role: "Expert Role"
  system_message: |
    You are an expert in domain X.
    Your responsibilities include:
    - Task 1
    - Task 2
  task: "Specific task to perform"
```

#### User Proxy Agent
```yaml
- name: "user_proxy"
  type: "user_proxy"
  code_execution_config: false
  human_input_mode: "NEVER"
  task: "Execute user-initiated tasks"
```

### System Messages

System messages define the agent's personality, expertise, and behavior:

```yaml
system_message: |
  You are a senior software architect with expertise in:
  - System design and architecture patterns
  - Technology stack selection
  - Scalability and performance planning
  
  Your responses should be:
  - Technically accurate and detailed
  - Focused on best practices
  - Include specific recommendations
```

### Tools Integration

Agents can be configured with specific tools:

```yaml
tools:
  - code_analyzer
  - security_scanner
  - performance_profiler
  - integration_tester
```

## Configuration Options

### Quality Gates

Define quality thresholds for workflow approval:

```yaml
config:
  quality_gates:
    min_code_quality_score: 8.0
    min_test_coverage: 85
    max_critical_vulnerabilities: 0
    max_performance_regression: 5
```

### Notifications

Configure workflow notifications:

```yaml
config:
  notifications:
    slack_channel: "#alerts"
    email_recipients: ["team@company.com"]
    on_failure: true
    on_success: true
```

### Environment Variables

Set environment-specific configuration:

```yaml
environment:
  BUILD_ENV: "production"
  DEPLOY_TARGET: "staging"
  LOG_LEVEL: "INFO"
```

## Context and Data Flow

### Context Passing

Agents automatically receive context from previous agents:

```yaml
# Agent receives context automatically
- name: "dependent_agent"
  task: "Process the analysis results from previous agent"
```

### Input/Output Specification

Define expected inputs and outputs:

```yaml
inputs:
  source_code: "path/to/code"
  requirements: "requirements.txt"

outputs:
  build_artifacts: "dist/"
  test_results: "test-results.xml"
```

## Examples

### Code Review Workflow

```yaml
name: "Code Review Process"
pattern: "sequential"

agents:
  - name: "static_analyzer"
    type: "assistant"
    role: "Static Code Analyzer"
    task: "Perform static code analysis"
    tools: [code_analyzer, security_scanner]
  
  - name: "human_reviewer"
    type: "assistant" 
    role: "Senior Developer"
    task: "Review code quality and architecture"
  
  - name: "test_validator"
    type: "assistant"
    role: "QA Engineer"
    task: "Validate test coverage and quality"

config:
  quality_gates:
    min_code_quality: 8.0
    min_test_coverage: 80
```

### Design Review Workflow

```yaml
name: "Design Review"
pattern: "graph"

nodes:
  - id: "design_analyzer"
    name: "Design Analyst"
    task: "Analyze design submission"
  
  - id: "ux_reviewer"
    name: "UX Reviewer"
    task: "Review user experience"
  
  - id: "tech_reviewer"
    name: "Technical Reviewer"
    task: "Assess technical feasibility"
  
  - id: "consolidator"
    name: "Review Consolidator"
    task: "Combine all feedback"

edges:
  - from: "design_analyzer"
    to: "ux_reviewer"
  - from: "design_analyzer"
    to: "tech_reviewer"
  - from: "ux_reviewer"
    to: "consolidator"
  - from: "tech_reviewer"
    to: "consolidator"
```

## Best Practices

1. **Clear Agent Roles**: Define specific, focused roles for each agent
2. **Comprehensive System Messages**: Provide detailed instructions and context
3. **Quality Gates**: Set measurable success criteria
4. **Error Handling**: Include timeout and failure handling
5. **Documentation**: Document workflow purpose and expected outcomes
6. **Testing**: Test workflows with sample data before production use

## Troubleshooting

### Common Issues

1. **Agent Timeout**: Increase `timeout_seconds` in config
2. **Context Loss**: Ensure proper context passing between agents
3. **Quality Gate Failures**: Review and adjust threshold values
4. **Dependency Errors**: Check edge definitions in graph patterns

### Debugging

Enable debug logging:

```yaml
config:
  debug: true
  log_level: "DEBUG"
```
