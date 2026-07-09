# GitHub Template Repository Management Guide

This guide explains how to use this template repository repeatedly and keep it organized.

## 🎯 Using the Template

### Method 1: Use as GitHub Template Repository (Recommended)

**One-time Setup:**

1. Upload the `github-template-repository` folder to GitHub as a public repository
2. Go to repository **Settings**
3. Check the box "Make this a template repository"
4. Save

**For Each New Project:**

1. Visit your template repository on GitHub
2. Click the green **"Use this template"** button
3. Name your new repository
4. GitHub will create a new repository with a copy of your template

### Method 2: Local Clone and Customize

```bash
# Copy template
cp -r github-template-repository my-new-project
cd my-new-project

# Start fresh git history
rm -rf .git
git init
git add .
git commit -m "Initial commit from template"

# Push to new GitHub repository
git remote add origin https://github.com/username/my-new-project.git
git push -u origin main
```

### Method 3: Using GitHub CLI

```bash
gh repo create my-project --template your-username/template-repo --public
```

## 📋 Project Checklist

When starting a new project from this template, follow this checklist:

### Immediate (Before any development)
- [ ] Clone or create repository from template
- [ ] Review directory structure
- [ ] Check all files are present

### Configuration (First hour)
- [ ] Copy `.env.example` → `.env`
- [ ] Update `README.md` with project name and description
- [ ] Update `LICENSE` with your copyright information
- [ ] Update `configs/config.yaml` with project defaults
- [ ] Update `.github/workflows/ci.yml` if needed

### Documentation (Before development)
- [ ] Fill in `docs/problem_statement.md`
- [ ] Document your `docs/architecture.md`
- [ ] Update `docs/implementation_notes.md` as you develop
- [ ] Review `deployment/DEPLOYMENT.md` and customize

### Setup & Testing (Before coding)
- [ ] Run `docker-compose up -d`
- [ ] Verify all services are healthy
- [ ] Run `pytest tests/`
- [ ] Test API health: `curl http://localhost:8000/health`
- [ ] Review and update `requirements.txt`

### Development Setup
- [ ] Install your LLM provider SDK
- [ ] Configure LLM provider in `.env`
- [ ] Customize your agents in `src/agents/`
- [ ] Customize your processors in `src/processing/`
- [ ] Add your data loaders in `src/ingestion/`
- [ ] Extend models in `src/database/models.py`
- [ ] Add API endpoints in `src/api/app.py`

### Before First Push
- [ ] All tests pass
- [ ] Code is formatted (black)
- [ ] No linting errors (flake8)
- [ ] Type hints are correct (mypy)
- [ ] Secrets are in `.env` (not in code)
- [ ] `.gitignore` is properly configured
- [ ] README.md is complete

### CI/CD Setup
- [ ] Review `.github/workflows/ci.yml`
- [ ] Update Python versions if needed
- [ ] Configure any required secrets
- [ ] Test workflow on first push

## 🔧 Common Customizations

### Add New Python Package

```bash
# Install the package
pip install your-package

# Add to requirements.txt
echo "your-package==1.0.0" >> requirements.txt

# Update Docker if needed
docker-compose up -d --build
```

### Update LLM Provider

**For OpenAI:**
```bash
pip install openai
echo "openai>=1.0" >> requirements.txt

# In .env
LLM_PROVIDER=openai
OPENAI_API_KEY=your_key
OPENAI_MODEL=gpt-4
```

**For Anthropic:**
```bash
pip install anthropic
echo "anthropic>=0.7" >> requirements.txt

# In .env
LLM_PROVIDER=anthropic
ANTHROPIC_API_KEY=your_key
ANTHROPIC_MODEL=claude-3-opus
```

**For Custom LLM:**
Implement `LLMProvider` interface in `src/llm/orchestration.py`

### Add Database Migrations

```bash
# If using Alembic
alembic init alembic

# Create migration for new models
alembic revision --autogenerate -m "Add new table"

# Apply migration
alembic upgrade head
```

### Add New Test File

```bash
# Create test file
touch tests/test_my_module.py

# Write test
cat > tests/test_my_module.py << 'EOF'
import pytest

def test_my_function():
    assert True

EOF

# Run test
pytest tests/test_my_module.py -v
```

### Add New API Endpoint

```python
# In src/api/app.py

@app.post("/api/v1/my-endpoint")
async def my_endpoint(request_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    My new endpoint description.
    
    Args:
        request_data: Input data
        
    Returns:
        Response data
    """
    logger.info(f"Processing request")
    
    try:
        # Implementation
        result = {"status": "success", "data": "your data"}
        return result
    except Exception as e:
        logger.error(f"Error: {e}")
        return {"status": "error", "message": str(e)}
```

### Add Configuration Option

```yaml
# In configs/config.yaml

your_feature:
  enabled: true
  setting1: "value1"
  setting2: 100
```

Then in your code:
```python
import yaml

with open("configs/config.yaml") as f:
    config = yaml.safe_load(f)
    
your_setting = config['your_feature']['setting1']
```

## 📊 Maintaining Your Template

### Regular Updates

Periodically update your template with:

1. **Security Updates**
   ```bash
   pip list --outdated
   pip install --upgrade package-name
   ```

2. **Dependency Updates**
   ```bash
   pip freeze > requirements.txt
   ```

3. **Test New Versions**
   ```bash
   pytest tests/ -v
   docker-compose up -d --build
   ```

4. **Commit Updates**
   ```bash
   git add requirements.txt setup.py
   git commit -m "Update dependencies"
   git push
   ```

### Template Versioning

Consider tagging releases of your template:

```bash
# Create release tag
git tag -a v1.0 -m "Template v1.0 - Base structure"
git push origin v1.0

# Create release tag for updates
git tag -a v1.1 -m "Template v1.1 - Updated dependencies"
git push origin v1.1
```

## 🚀 Scaling Your Template

### Multiple Template Variants

You might create specialized templates for different project types:

```
templates/
├── template-base/              # Base template (current)
├── template-data-pipeline/     # For ETL/data projects
├── template-api-service/       # For API-focused projects
├── template-ml-training/       # For ML/training projects
└── template-agent-system/      # For multi-agent systems
```

### Managing Template Variants

```bash
# Clone base template as starting point
cp -r template-base template-specialized
cd template-specialized

# Customize for specific use case
# Remove unnecessary modules
# Add specialized ones
# Update dependencies

# Push as new template repository
git init
git remote add origin https://github.com/username/template-specialized
git push -u origin main
```

## 📈 Best Practices

### 1. Keep Template Clean
- Remove project-specific code
- Keep only reusable boilerplate
- Document all components
- Ensure tests pass

### 2. Document Well
- Add docstrings to all functions
- Explain architectural choices
- Include examples in README
- Keep changelog updated

### 3. Security First
- Don't commit secrets
- Use .env.example for variables
- Review dependencies regularly
- Run security scans in CI

### 4. Test Thoroughly
- Aim for >80% coverage
- Test all major components
- Include edge cases
- Run tests in CI

### 5. Version Control
- Clear commit messages
- Use semantic versioning
- Tag releases
- Maintain CHANGELOG.md

## 🔍 Auditing Your Template

Regular audits ensure quality:

```bash
#!/bin/bash
# Template audit script

echo "=== Template Audit ==="

echo "✓ Checking Python syntax..."
python -m py_compile src/**/*.py

echo "✓ Running tests..."
pytest tests/ -v

echo "✓ Checking code quality..."
black --check src/
flake8 src/
mypy src/

echo "✓ Checking for secrets..."
grep -r "password\|api_key\|secret" src/ | grep -v "# noqa"

echo "✓ Docker build test..."
docker build -t template-test .

echo "=== Audit Complete ==="
```

## 📞 Template Repository Checklist

For your main template repository on GitHub:

- [ ] Repository is public (if sharing)
- [ ] "Make this a template repository" is checked
- [ ] README.md explains template purpose
- [ ] LICENSE is included
- [ ] SETUP.md has clear instructions
- [ ] Example .env file exists
- [ ] CI/CD workflow is configured
- [ ] All tests pass
- [ ] Docker builds successfully
- [ ] Documentation is complete

## 🎓 Examples

### Project from Template: Data Processing Service

```bash
# 1. Create from template on GitHub
# Use this template → Create repository → "data-processor"

# 2. Clone and setup
git clone https://github.com/username/data-processor
cd data-processor

# 3. Customize
cp .env.example .env
# Edit .env with your data sources

# 4. Update documentation
vim README.md          # Describe your data processor
vim docs/architecture.md  # Explain processing pipeline
vim docs/problem_statement.md  # Define the problem

# 5. Implement
# Add custom loaders in src/ingestion/
# Add processing steps in src/processing/
# Add API endpoints in src/api/

# 6. Test and deploy
docker-compose up -d
pytest tests/ -v
git push
```

### Project from Template: AI Agent System

```bash
# 1. Create from template on GitHub
# 2. Setup locally
git clone && cd project
cp .env.example .env

# Configure LLM provider
echo "ANTHROPIC_API_KEY=your_key" >> .env

# 3. Customize agents
vim src/agents/agent.py  # Create your custom agents

# 4. Add agent-specific features
# Implement agent reasoning in src/agents/
# Add agent API endpoints in src/api/

# 5. Setup orchestration
vim src/llm/orchestration.py  # Configure agent workflows

# 6. Test
docker-compose up -d
pytest tests/ -v
curl http://localhost:8000/health
```

---

**Happy templating! 🎉**

For detailed setup instructions, see `github-template-repository/SETUP.md`
