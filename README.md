# Multi-Agent Template

## 🎯 Overview

This is a **hierarchical multi-agent template** demonstrating clean agent architecture with a main LLM coordinator and sequential sub-agents. Built with Google ADK 2.17 (Python 3.11+) for scalable agent workflows.

## 🏗️ Architecture

```
main_agent/
├── __init__.py              # Package exports (root_agent, sequential_agent)
├── .env.template           # Environment variables template
├── config.py               # Shared model name (ADK_MODEL, default gemini-flash-latest)
├── agent.py                # root_agent definition + run_once() helper
├── prompt.py               # get_instruction() function
├── tools.py                # Tools + AgentTool integration
├── sub_agents/             # Sub-agents directory
│   ├── __init__.py
│   └── sequential_agent/   # Sequential Agent (SequentialAgent)
│       ├── __init__.py
│       ├── agent.py        # 3-step LlmAgent workflow
│       └── prompt.py       # Individual step prompts
tests/
└── test_agents.py          # Offline structure tests + optional live test
pytest.ini
README.md                   # This documentation
requirements.txt            # Dependencies (google-adk[mcp]==2.17.1)
```

## 🚀 Setup & Installation

### 1. Create Virtual Environment
```bash
# Create virtual environment (Python 3.11 or later)
python3.13 -m venv .venv      # or: uv venv -p 3.13

# Activate virtual environment
# On macOS/Linux:
source .venv/bin/activate
# On Windows:
.venv\Scripts\activate
```

### 2. Install Dependencies
```bash
# Install Google ADK and dependencies
pip install -r requirements.txt
```

### 3. Configure Environment
```bash
# Copy environment template
cp main_agent/.env.template main_agent/.env

# Edit .env file with your API keys and settings
```

### 4. Launch ADK Web Interface
```bash
# Start ADK web server
adk web

# Open browser to http://localhost:8000
# Navigate to your agent in the web interface
```

### 5. Launch from Command Line
```bash
# Run agent directly
adk run main_agent
# or run the example conversation
python -m main_agent.agent
```

### 6. Run the Tests
```bash
pytest          # the live Gemini test runs only when GOOGLE_API_KEY is set
```

## 🚀 Quick Start

### 1. Basic Usage
```python
from main_agent import root_agent, sequential_agent

# Access the main agent
main_agent = root_agent

# Example input format
input_data = {
    "text": "Hello, how are you today?",
    "target_language": "french",
    "source_language": "english",  # optional - will auto-detect
    "preserve_formatting": True
}

# Execute via ADK interface
# response = main_agent.execute(input_data)
```

### 2. Agent Structure
```python
from main_agent import root_agent
from main_agent.sub_agents.sequential_agent import sequential_agent

# Main coordinator agent (LlmAgent)
print(f"Main Agent: {root_agent.name}")

# Sequential processing agent (SequentialAgent with 3 steps)
print(f"Sequential Agent: {sequential_agent.name}")
```

## 🤖 Agent Architecture

### Main Agent (root_agent)
- **Type**: `LlmAgent`
- **Model**: `gemini-flash-latest` (override with `ADK_MODEL`)
- **Role**: Primary coordinator and orchestrator
- **Tools**: Function tools + AgentTool(sequential_agent)
- **Responsibilities**:
  - Receive and parse input requests
  - Coordinate with sub-agents via AgentTool
  - Return structured responses

### Sequential Agent (sequential_agent)
- **Type**: `SequentialAgent`
- **Sub-Agents**: 3 LlmAgents in sequence
- **Role**: Multi-step processing workflow
- **Steps**:
  1. **language_detector** → `detected_language`
  2. **translator** → `translated_text`
  3. **result_formatter** → `final_result`

## 📋 Agent Execution Flow

### 1. Main Agent Workflow
```
Input → Parse Request → AgentTool(sequential_agent) → Monitor → Return Result
```

### 2. Sequential Agent Workflow
```
Step 1: language_detector (LlmAgent)
   ↓ (detected_language)
Step 2: translator (LlmAgent)
   ↓ (translated_text)
Step 3: result_formatter (LlmAgent)
   ↓ (final_result)
```

## 🛠️ Key Features

### ✅ Modern ADK Architecture
- **Google ADK 2.17**: Google's agent framework
- **LlmAgent + SequentialAgent**: Proper agent types
- **AgentTool Integration**: Sub-agent coordination
- **Gemini Flash (latest)**: model name configurable in one place

### ✅ Clean Code Structure
- **Modular Design**: Separate prompt/tool files
- **Package Exports**: Easy import via `__init__.py`
- **Tool Integration**: FunctionTool + AgentTool
- **Type Hints**: Proper Python typing

### ✅ Template Features
- **Hierarchical Agents**: Main + Sequential sub-agents
- **Step-by-Step Processing**: 3-step workflow
- **Output Keys**: Structured data flow
- **Extensible Design**: Easy to customize

### ✅ Development Ready
- **Requirements.txt**: All dependencies listed
- **Import Structure**: Clean package organization
- **Environment Template**: Easy configuration
- **Testing Ready**: Pytest configuration

## 🛠️ Available Tools

### Function Tools
- **`detect_language(text)`**: Simple language detection for English, French, Spanish
- **`clean_text(text)`**: Text preprocessing (removes extra spaces, normalizes format)

### Agent Tools
- **`AgentTool(sequential_agent)`**: Delegates to 3-step sequential processing

## 📊 Agent Input/Output Formats

### Input Format
```json
{
  "text": "Hello, how are you today?",
  "target_language": "french",
  "source_language": "english",
  "context": "casual conversation",
  "preserve_formatting": true
}
```

### Output Format
```json
{
  "status": "success|error",
  "message": "Processing completed successfully",
  "result": {
    "original_text": "Hello, how are you today?",
    "processed_text": "Bonjour, comment allez-vous aujourd'hui?",
    "source_language": "english",
    "target_language": "french",
    "confidence_score": 0.95,
    "processing_time": "1.2s"
  }
}
```

## 🔧 Customization

### Adding New Sub-Agents
1. Create new directory in `main_agent/sub_agents/`
2. Implement `agent.py` with LlmAgent or SequentialAgent
3. Create `prompt.py` with instruction functions
4. Add AgentTool to main agent's tools list
5. Update package exports in `__init__.py` files

### Modifying Sequential Steps
1. Edit step prompts in `main_agent/sub_agents/sequential_agent/prompt.py`
2. Update LlmAgent configurations in `agent.py`
3. Modify output_key names for data flow
4. Test step-by-step execution

### Extending Tools
1. Add new functions to `main_agent/tools.py`
2. Create FunctionTool instances in `get_main_agent_tools()`
3. Import and use in agent configurations
4. Document new tool capabilities

## 🧪 Testing

### Run Basic Tests
```bash
pytest -v       # 4 offline tests; the live Gemini test needs GOOGLE_API_KEY
```

### Validation Checklist
- ✅ Agents import without errors
- ✅ Prompts load correctly via functions
- ✅ Tools are accessible and functional
- ✅ AgentTool integration works
- ✅ Package structure is clean
- ✅ Dependencies are satisfied

## 📚 Integration with Worker-QA

This template is designed to integrate seamlessly with the Worker-QA project:

1. **Rename Package** - Change `main_agent` to your agent name
2. **Customize Agents** - Modify prompts and agent configurations
3. **Add Domain Tools** - Integrate with MCP toolsets and databases
4. **Update Dependencies** - Add project-specific requirements
5. **Test Integration** - Validate with Worker-QA workflows

## 💡 Best Practices

### Agent Design
- Use LlmAgent for single-step processing
- Use SequentialAgent for multi-step workflows
- Keep prompts in separate functions for maintainability
- Use AgentTool for sub-agent coordination

### Tool Integration
- Create FunctionTool for simple functions
- Use MCPToolset for external service integration
- Combine tools in get_tools() functions
- Document tool capabilities clearly

### Package Structure
- Export main agents in `__init__.py`
- Use relative imports within packages
- Keep requirements.txt updated
- Follow consistent naming conventions

## 🔄 Next Steps

1. **Clone Template** - Copy this template to your agent name
2. **Customize Prompts** - Update instruction functions for your domain
3. **Add Domain Tools** - Integrate with databases, APIs, browsers
4. **Configure Environment** - Set up API keys and settings
5. **Test Thoroughly** - Validate agent behavior and tool integration
6. **Document Usage** - Update README with your specific use case

## 📖 Related Documentation

- [Google ADK Documentation](https://developers.google.com/adk) - Official ADK docs
---

**Ready to build your multi-agent system?** Start by copying this template and customizing the agents for your specific domain!