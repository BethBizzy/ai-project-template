# GitHub Template Repository - Quick Start Guide

This package contains a complete, production-ready template repository structure for LLM/AI projects with Python, FastAPI, PostgreSQL, and Docker.

## 📦 What's Included

This template comes with:

### Core Structure
- ✅ Complete directory structure optimized for LLM projects
- ✅ Pre-configured Python modules (ingestion, processing, agents, LLM, database, API)
- ✅ Database models with SQLAlchemy ORM
- ✅ FastAPI REST API with example endpoints
- ✅ Docker and Docker Compose setup
- ✅ GitHub Actions CI/CD pipeline
- ✅ Comprehensive documentation templates

### Features
- 🔧 Multi-stage Docker builds for production optimization
- 📊 Database service with PostgreSQL
- 🧪 Testing setup with pytest
- 📝 Code quality tools (black, flake8, mypy)
- 🚀 CI/CD workflow with testing and security scanning
- 📚 Complete documentation examples
- 🔐 Security best practices included
- 🌐 CORS and middleware pre-configured

### Documentation
- Problem statement template
- Architecture documentation template
- Implementation notes template
- Deployment guide
- Setup instructions
- API documentation

## 🚀 Quick Start

### Step 1: Download the Template

The `github-template-repository` folder contains your complete template.

### Step 2: Create Your GitHub Repository

#### Using GitHub UI:
1. Go to GitHub and create a new repository
2. Copy the files from `github-template-repository` to your new repo
3. OR: Click "Use this template" if you upload this as a template repository first

#### Using Command Line:
```bash
# Clone or copy the template
cp -r github-template-repository my-new-project
cd my-new-project

# Initialize git
git init
git add .
git commit -m "Initial commit from template"

# Push to your GitHub repository
git remote add origin https://github.com/yourusername/my-new-project.git
git branch -M main
git push -u origin main
```

### Step 3: Customize for Your Project

Update these key files:

```bash
# 1. Edit README.md
# - Change project title
# - Update project description
# - Update contact info

# 2. Copy and customize environment file
cp .env.example .env
# Edit .env with your settings

# 3. Update configuration
# Edit configs/config.yaml with your settings

# 4. Update documentation
# Edit docs/problem_statement.md
# Edit docs/architecture.md
# Edit docs/implementation_notes.md
```

### Step 4: Set Up Development Environment

#### Option A: Docker Compose (Recommended)
```bash
docker-compose up -d
# All services will start:
# - API: http://localhost:8000
# - Database: localhost:5432
# - PgAdmin: http://localhost:5050
```

#### Option B: Local Python Environment
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python -m uvicorn src.api.app:app --reload
```

### Step 5: Verify Everything Works

```bash
# Check API is running
curl http://localhost:8000/health

# Run tests
pytest tests/ -v

# Check code quality
black src/
flake8 src/
mypy src/
```

## 📁 Project Structure

```
project-name/
├── README.md                          # Project documentation
├── LICENSE                            # MIT License
├── SETUP.md                          # Setup instructions
├── .env.example                      # Environment template
├── .gitignore                        # Git ignore rules
│
├── docs/                             # Documentation
│   ├── problem_statement.md          # Problem definition
│   ├── architecture.md               # System design
│   └── implementation_notes.md       # Implementation details
│
├── src/                              # Application code
│   ├── ingestion/                    # Data loading
│   │   └── loaders.py
│   ├── processing/                   # Data pipeline
│   │   └── pipeline.py
│   ├── agents/                       # AI agents
│   │   └── agent.py
│   ├── llm/                          # LLM integration
│   │   ├── prompts.py
│   │   └── orchestration.py
│   ├── database/                     # Data models
│   │   └── models.py
│   └── api/                          # REST API
│       └── app.py
│
├── tests/                            # Unit and integration tests
├── notebooks/                        # Jupyter notebooks
├── data/                             # Data storage (gitignored)
├── configs/                          # Configuration files
│   └── config.yaml
│
├── deployment/                       # Deployment guides
│   └── DEPLOYMENT.md
│
├── Dockerfile                        # Container configuration
├── docker-compose.yml                # Multi-container setup
├── requirements.txt                  # Python dependencies
└── .github/
    └── workflows/
        └── ci.yml                    # GitHub Actions CI/CD
```

## 🛠️ Key Technologies

- **Framework**: FastAPI
- **Database**: PostgreSQL + SQLAlchemy ORM
- **Container**: Docker & Docker Compose
- **LLM Support**: Pre-configured for OpenAI, Anthropic, or custom providers
- **Testing**: pytest with coverage
- **Code Quality**: black, flake8, mypy
- **CI/CD**: GitHub Actions
- **Deployment**: Docker, Kubernetes-ready

## 📝 Customization Guide

### Add Your LLM Provider

```python
# In src/llm/orchestration.py

class MyLLMProvider(LLMProvider):
    def __init__(self, api_key: str):
        self.api_key = api_key
    
    def generate(self, prompt: str, **kwargs) -> LLMResponse:
        # Your implementation
        pass
    
    def chat(self, messages: List[Message], **kwargs) -> LLMResponse:
        # Your implementation
        pass
```

### Add New API Endpoints

```python
# In src/api/app.py

@app.post("/api/v1/my-endpoint")
async def my_endpoint(data: Dict[str, Any]) -> Dict[str, Any]:
    # Your implementation
    return {"status": "success"}
```

### Add New Database Models

```python
# In src/database/models.py

class MyModel(Base, BaseModel):
    __tablename__ = "my_table"
    
    field1 = Column(String(255))
    field2 = Column(Integer)
```

## 🧪 Testing

```bash
# Run all tests
pytest tests/ -v

# Run specific test file
pytest tests/test_module.py -v

# Run with coverage
pytest tests/ --cov=src --cov-report=html

# Run tests in Docker
docker-compose exec api pytest tests/ -v
```

## 📦 Deployment

### Docker Deployment
```bash
# Build image
docker build -t myproject:latest .

# Run container
docker run -p 8000:8000 myproject:latest
```

### Kubernetes Deployment
```bash
# Apply deployment
kubectl apply -f deployment/kubernetes.yaml

# Scale
kubectl scale deployment myproject-api --replicas=5
```

See `deployment/DEPLOYMENT.md` for detailed deployment instructions.

## 🔒 Security Considerations

This template includes security best practices:

- ✅ Non-root Docker user
- ✅ Environment variable management
- ✅ CORS configuration
- ✅ Input validation
- ✅ Error handling
- ✅ Health checks
- ✅ Logging and monitoring setup

## 📚 Documentation Files

Each project gets documentation templates:

1. **README.md** - Project overview and quick start
2. **SETUP.md** - Detailed setup instructions
3. **docs/problem_statement.md** - Problem definition
4. **docs/architecture.md** - System design
5. **docs/implementation_notes.md** - Implementation details
6. **deployment/DEPLOYMENT.md** - Deployment guide

## 🔄 GitHub Actions CI/CD

The template includes a comprehensive CI/CD pipeline that:

- Runs tests on multiple Python versions
- Checks code quality (linting, formatting, type checking)
- Builds Docker images
- Scans for security vulnerabilities
- Uploads coverage reports

Trigger: Automatically on push to `main` or `develop` branches, and on pull requests.

## 🐛 Troubleshooting

### Port Already in Use
```bash
lsof -i :8000  # Find process
kill -9 <PID>  # Kill process
```

### Database Connection Error
```bash
docker-compose logs db  # Check database logs
docker-compose restart db  # Restart database
```

### Module Import Errors
```bash
pip install -r requirements.txt --force-reinstall
# Or rebuild Docker
docker-compose up -d --build
```

## ✅ Pre-Deployment Checklist

- [ ] Update README.md with your project info
- [ ] Configure .env file with your settings
- [ ] Update documentation in docs/
- [ ] Add your LLM provider configuration
- [ ] Write tests for your code
- [ ] Test locally with Docker Compose
- [ ] Update GitHub Actions workflow if needed
- [ ] Review security settings
- [ ] Set repository as template (if desired)

## 📞 Support Resources

- **FastAPI Docs**: https://fastapi.tiangolo.com/
- **SQLAlchemy Docs**: https://docs.sqlalchemy.org/
- **Docker Docs**: https://docs.docker.com/
- **GitHub Actions**: https://docs.github.com/en/actions
- **PostgreSQL Docs**: https://www.postgresql.org/docs/

## 📄 License

The template is provided as-is. See LICENSE file in the template for details.

---

## Next Steps

1. **Download**: Extract the `github-template-repository` folder
2. **Customize**: Update files for your project
3. **Test**: Run locally with Docker Compose
4. **Deploy**: Follow deployment guide
5. **Develop**: Start building your project!

**Happy building! 🚀**

---

**Questions?** Check the detailed setup guide in `github-template-repository/SETUP.md`
