# Pytest Framework for File Isolation & Resource Management

A comprehensive pytest framework implementation with advanced file-level isolation, QoS traffic control, and quota management capabilities.

## Features

### ✅ Core Functionality
- **File-Level Isolation**: Complete isolation between test scenarios using advanced containerization
- **QoS Traffic Control**: Directory-based traffic throttling and bandwidth management
- **Quota Management**: Disk space and resource quota enforcement per directory
- **Environment Matching**: Intelligent environment requirement declaration and matching algorithms
- **Conflict Resolution**: Comprehensive conflict detection and resolution rules

### 🏗️ Architecture
- **Modular Design**: Clean separation of concerns across components
- **Plugin System**: Extensible architecture for custom implementations
- **Configuration-Driven**: YAML-based configuration with environment overrides
- **Comprehensive Logging**: Structured logging with different verbosity levels

## Quick Start

### Installation
```bash
pip install -r requirements.txt
```

### Basic Usage
```bash
# Run all tests
pytest

# Run with file isolation
pytest --isolation-mode=file

# Run with QoS control
pytest --qos-enabled --bandwidth-limit=100MB

# Run with quota management
pytest --quota-enabled --disk-limit=1GB
```

### Configuration
Create a `pytest.ini` file in your project root:
```ini
[tool:pytest]
addopts = --isolation-mode=auto --qos-enabled --quota-enabled
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
```

## Architecture Overview

```
src/pytest_framework/
├── core/               # Core framework components
├── isolation/          # File-level isolation implementation
├── qos/               # QoS traffic control
├── quota/             # Quota management
├── environment/       # Environment matching
├── conflicts/         # Conflict resolution
└── utils/             # Shared utilities
```

## Development

### Running Tests
```bash
# Run all tests
pytest tests/

# Run with coverage
pytest --cov=src/pytest_framework tests/

# Run specific test modules
pytest tests/test_isolation.py -v
```

### Building Documentation
```bash
cd docs/
make html
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Add comprehensive tests
4. Update documentation
5. Submit a pull request

## License

MIT License - see LICENSE file for details.

## Version

Current version: 1.0.0