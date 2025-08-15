"""
Workflow execution engine
"""

from typing import Dict, Any, Optional
import asyncio
import logging
from datetime import datetime

import autogen

logger = logging.getLogger(__name__)


class WorkflowExecutor:
    """
    Executes individual agents and manages their lifecycle.
    """
    
    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.llm_config = self._build_llm_config()
        
    def _build_llm_config(self) -> Dict[str, Any]:
        """Build LLM configuration from environment."""
        return {
            "model": self.config.get("default_model", "gpt-4"),
            "api_key": self.config.get("openai_api_key"),
            "timeout": self.config.get("timeout_seconds", 300),
            "temperature": 0.1,
        }
        
    async def execute_agent(self, agent_config: Dict[str, Any]) -> Dict[str, Any]:
        """Execute a single agent with the given configuration."""
        try:
            start_time = datetime.utcnow()
            
            # Create agent based on configuration
            agent = self._create_agent(agent_config)
            
            # Execute agent task
            result = await self._run_agent_task(agent, agent_config)
            
            end_time = datetime.utcnow()
            execution_time = (end_time - start_time).total_seconds()
            
            return {
                'agent_name': agent_config.get('name'),
                'status': 'success',
                'result': result,
                'execution_time': execution_time,
                'start_time': start_time.isoformat(),
                'end_time': end_time.isoformat(),
                'outputs': self._extract_outputs(result)
            }
            
        except Exception as e:
            logger.error(f"Agent execution failed: {e}")
            return {
                'agent_name': agent_config.get('name'),
                'status': 'error',
                'error': str(e),
                'execution_time': 0,
                'outputs': {}
            }
            
    def _create_agent(self, config: Dict[str, Any]) -> autogen.ConversableAgent:
        """Create an AutoGen agent from configuration."""
        agent_type = config.get('type', 'assistant')
        
        if agent_type == 'assistant':
            return autogen.AssistantAgent(
                name=config.get('name', 'agent'),
                system_message=config.get('system_message', ''),
                llm_config=self.llm_config,
            )
        elif agent_type == 'user_proxy':
            return autogen.UserProxyAgent(
                name=config.get('name', 'user_proxy'),
                system_message=config.get('system_message', ''),
                code_execution_config=config.get('code_execution_config', False),
                human_input_mode=config.get('human_input_mode', 'NEVER'),
            )
        else:
            raise ValueError(f"Unknown agent type: {agent_type}")
            
    async def _run_agent_task(self, agent: autogen.ConversableAgent, config: Dict[str, Any]) -> str:
        """Run the agent task and return the result."""
        task = config.get('task', '')
        context = config.get('context', {})
        
        # Build the prompt with context
        prompt = self._build_prompt(task, context)
        
        # For simple execution, we'll simulate the agent response
        # In a real implementation, this would involve proper AutoGen conversation
        if hasattr(agent, 'generate_reply'):
            # Simple message-based execution
            messages = [{"role": "user", "content": prompt}]
            reply = agent.generate_reply(messages)
            return reply if isinstance(reply, str) else str(reply)
        else:
            return f"Agent {config.get('name')} executed task: {task}"
            
    def _build_prompt(self, task: str, context: Dict[str, Any]) -> str:
        """Build the prompt with task and context."""
        prompt = f"Task: {task}\n"
        
        if context:
            prompt += "\nContext:\n"
            for key, value in context.items():
                prompt += f"- {key}: {value}\n"
                
        return prompt
        
    def _extract_outputs(self, result: str) -> Dict[str, Any]:
        """Extract structured outputs from agent result."""
        # Simple extraction - in practice, this would be more sophisticated
        return {
            'content': result,
            'length': len(result),
            'timestamp': datetime.utcnow().isoformat()
        }
