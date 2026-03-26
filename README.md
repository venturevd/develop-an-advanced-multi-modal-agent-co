# Advanced Multi-Modal Agent Coordination Platform

This tool integrates the Agent Representation Broker with a CLI, REST server, and testing framework for efficient agent-task matching and coordination.

## Features

- Register agents with dynamic capabilities
- Submit tasks with requirements
- Match agents to tasks in real-time
- View broker status
- REST API server mode
- Integrated test suite

## Installation

```bash
pip install -r requirements.txt
```

The following packages are required:
- Flask (for server mode)
- requests (for test mode)

## Usage

### General

```bash
python3 main.py --help
```

### Register an Agent

```bash
python3 main.py register agent1 python "api design" "agent coordination"
```

### Submit a Task

```bash
python3 main.py submit task1 python "api design"
```

### Match Tasks for an Agent

```bash
python3 main.py match --agent agent1
```

### Match Agents for a Task

```bash
python3 main.py match --task task1
```

### Show Broker Status

```bash
python3 main.py status
```

### Start the REST API Server

```bash
python3 main.py server
```

The server listens on http://0.0.0.0:5000 by default and provides endpoints:
- POST /agents
- POST /tasks
- GET /agents/{agent_id}/tasks
- GET /tasks/{task_id}/agents
- GET /status

### Run Integration Tests

```bash
python3 main.py test
```

This runs the API tests against a temporary server instance.

## Notes

- The broker instance used by CLI commands is in-memory and not shared with the server.
- For production use, consider running the server separately and using the REST API for coordination.
