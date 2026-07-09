# GitHub Template Repository Setup Guide

This is a reusable template repository for LLM/AI projects. Follow these steps to use it for your new projects.

## Step 1: Create Your Repository from Template

### Option A: Using GitHub Web Interface

1. Go to the template repository
2. Click the green **"Use this template"** button (near the Clone button)
3. Select **"Create a new repository"**
4. Name your repository
5. Add description
6. Choose visibility (Public/Private)
7. Click **"Create repository from template"**

### Option B: Using GitHub CLI

```bash
gh repo create my-project --template original-template-owner/template-repo-name --public
```

### Option C: Manual Clone

```bash
# Clone the template
git clone <template-url> my-project
cd my-project

# Remove template git history and create fresh repo
rm -rf .git
git init
git add .
git commit -m "Initial commit from template"

# Create repository on GitHub and push
git remote add origin <your-new-repo-url>
git branch -M main
git push -u origin main
```

## Step 2: Customize Your Repository

### 1. Update Project Metadata

**README.md**
```bash
# Replace these sections:
- Project Name (in headers)
- Overview
- Project description
- Contact information
```

**LICENSE**
```bash
# Update copyright year and owner:
sed -i 's/Copyright (c) 2024 Your Company/Copyright (c) 2024 Your Company/' LICENSE
```

**configs/config.yaml**
```yaml
app:
  name: "Your Project Name"
  version: "1.0.0"
```

### 2. Environment Variables

```bash
# Copy and customize environment template
cp .env.example .env

# Edit .env with your values:
# - LLM Provider configuration
# - Database credentials
# - API keys
# - Custom settings
```

### 3. Update Documentation

- [ ] Edit `docs/problem_statement.md`
- [ ] Edit `docs/architecture.md`
- [ ] Edit `docs/implementation_notes.md`

## Step 3: Install Dependencies

### Using Docker Compose (Recommended)

```bash
# Start all services
docker-compose up -d

# Check if everything is running
docker-compose ps

# View logs
docker-compose logs -f api
```

### Manual Installation

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install development dependencies (optional)
pip install -e ".[dev]"
```

## Step 4: Configure Your LLM Provider

Choose your LLM provider and configure:

### OpenAI

```bash
# .env
LLM_PROVIDER=openai
OPENAI_API_KEY=your_key_here
OPENAI_MODEL=gpt-4
```

### Anthropic

```bash
# .env
LLM_PROVIDER=anthropic
ANTHROPIC_API_KEY=your_key_here
ANTHROPIC_MODEL=claude-3-opus
```

### Mock (for testing)

```bash
# .env
LLM_PROVIDER=mock
```

Then update `requirements.txt` with the appropriate SDK:

```bash
# For OpenAI
pip install openai

# For Anthropic
pip install anthropic

# Then update requirements.txt
pip freeze | grep -E "openai|anthropic" >> requirements.txt
```

## Step 5: Database Setup

### Using Docker Compose

Database is automatically set up. Connect to it:

```bash
# Access database
docker-compose exec db psql -U postgres

# In postgres shell:
\l                          # List databases
\c project_db               # Connect to database
\dt                         # List tables
```

### Manual Setup

```bash
# Create database
createdb project_db

# Run migrations (if using Alembic)
alembic upgrade head
```

## Step 6: Verify Installation

### Health Check

```bash
# API should be running on http://localhost:8000
curl http://localhost:8000/health
# Expected: {"status": "healthy"}
```

### Run Tests

```bash
pytest tests/ -v
```

### Check Code Quality

```bash
# Lint
flake8 src/ tests/

# Format check
black --check src/

# Type check
mypy src/
```

## Step 7: Project Structure Customization

### Add/Remove Components

The template includes these main components:

- **Ingestion** (`src/ingestion/`) - Data loading
- **Processing** (`src/processing/`) - Data pipeline
- **Agents** (`src/agents/`) - Autonomous agents
- **LLM** (`src/llm/`) - Language model integration
- **Database** (`src/database/`) - Data persistence
- **API** (`src/api/`) - REST API endpoints

Feel free to add or remove as needed.

### Create New Modules

```bash
# Create new module
mkdir -p src/my_module

# Add module files
touch src/my_module/__init__.py
touch src/my_module/main.py
touch tests/test_my_module.py
```

## Step 8: Set Up CI/CD

The template includes GitHub Actions workflow (`.github/workflows/ci.yml`).

### Customize Workflow

Edit `.github/workflows/ci.yml` to:
- [ ] Update Python versions
- [ ] Add/remove linting steps
- [ ] Configure test requirements
- [ ] Set up deployment steps

## Step 9: Make Repository a Template

To allow others to use your project as a template:

1. Go to repository **Settings**
2. Scroll to "Code and automation" → "Template repository"
3. Check "Make this a template repository"

## Quick Reference Commands

### Docker Compose

```bash
docker-compose up -d              # Start all services
docker-compose down               # Stop services
docker-compose logs -f api        # View logs
docker-compose ps                 # Check status
docker-compose exec api bash      # Access container shell
```

### Local Development

```bash
source venv/bin/activate          # Activate virtual environment
pip install -r requirements.txt   # Install dependencies
pytest tests/ -v                  # Run tests
black src/                        # Format code
flake8 src/                       # Lint code
mypy src/                         # Type check
```

### API Endpoints

- Health Check: `GET /health`
- Process Data: `POST /api/v1/process`
- Analyze Content: `POST /api/v1/analyze`
- Execute Agent: `POST /api/v1/agent/execute`

## Troubleshooting

### Port Already in Use

```bash
# Find process on port 8000
lsof -i :8000

# Kill process
kill -9 <PID>

# Or use different port in docker-compose.yml
```

### Database Connection Error

```bash
# Check database is running
docker-compose logs db

# Verify DATABASE_URL
echo $DATABASE_URL

# Restart database
docker-compose restart db
```

### Module Import Errors

```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall

# Or in Docker
docker-compose up -d --build
```

## Next Steps

1. **Start Development**: Begin adding your project-specific code
2. **Update Tests**: Write tests for your implementations
3. **Configure CI/CD**: Customize GitHub Actions for your needs
4. **Deploy**: Follow `deployment/DEPLOYMENT.md`
5. **Document**: Keep documentation up-to-date

## Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)
- [Docker Documentation](https://docs.docker.com/)
- [GitHub Actions Documentation](https://docs.github.com/en/actions)

## Support

For questions or issues:
1. Check the troubleshooting section above
2. Review the documentation in `docs/`
3. Check GitHub Issues in the original template repository
4. Consult the framework documentation for your chosen stack

---

**Happy coding! 🚀**
