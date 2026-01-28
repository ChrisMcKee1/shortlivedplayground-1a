---
name: Python Coding Guidelines & Best Practices
description: Enterprise-grade Python development guidelines emphasizing SOLID design principles, modular architecture, code quality, and type safety.
applyTo: "**/*.py"
---

# Python Coding Standards & Best Practices

## Core Philosophy
- **Modularity over Monoliths**: Break code into small, focused, single-responsibility modules. No file should exceed ~300 lines.
- **SOLID Design Principles**: Apply dependency injection, liskov substitution, interface segregation, and single responsibility.
- **Explicit over Implicit**: Follow PEP 20 (The Zen of Python); prioritize readability and clarity above all.
- **Type Safety**: Use type hints throughout; aim for 100% type coverage with `mypy --strict`.

## Project Structure & Organization

### Directory Layout
```
project/
├── src/                          # Main application code
│   ├── __init__.py
│   ├── core/                     # Core abstractions & interfaces
│   │   ├── __init__.py
│   │   ├── base.py               # Abstract base classes
│   │   └── interfaces.py         # Protocol definitions
│   ├── models/                   # Data classes, Pydantic models
│   │   ├── __init__.py
│   │   └── config.py
│   ├── services/                 # Business logic & orchestration
│   │   ├── __init__.py
│   │   ├── service_a.py
│   │   └── service_b.py
│   ├── infrastructure/           # External integrations
│   │   ├── __init__.py
│   │   └── clients/
│   ├── utils/                    # Pure utility functions
│   │   ├── __init__.py
│   │   └── helpers.py
│   └── main.py                   # Entrypoint
├── tests/                        # Test suite
│   ├── __init__.py
│   ├── unit/
│   ├── integration/
│   └── fixtures/
├── pyproject.toml                # Modern Python project config
├── setup.py                      # (if needed for legacy tools)
├── requirements.txt              # Runtime deps
├── requirements-dev.txt          # Development deps
├── .pre-commit-config.yaml       # Git hook automation
├── pyproject.toml                # Tooling config (black, mypy, pytest, etc.)
└── README.md
```

## Code Quality & Static Analysis

### Required Tools
- **black**: Automatic code formatting (`black src/ tests/`)
- **isort**: Import sorting (`isort src/ tests/`)
- **pylint** or **ruff**: Linting (`pylint src/` or `ruff check src/`)
- **mypy**: Type checking (`mypy --strict src/`)
- **vulture**: Dead code detection (`vulture src/ --min-confidence 80`)
- **pytest**: Testing (`pytest --cov=src tests/`)
- **bandit**: Security scanning (`bandit -r src/`)

### Configuration (pyproject.toml)
```toml
[tool.black]
line-length = 100
target-version = ['py310', 'py311', 'py312']
exclude = '/(\.git|\.venv|build|dist)/'

[tool.isort]
profile = "black"
line_length = 100
skip_gitignore = true

[tool.mypy]
strict = true
warn_unused_configs = true
disallow_untyped_defs = true
disallow_incomplete_defs = true
check_untyped_defs = true
no_implicit_optional = true
warn_redundant_casts = true
warn_unused_ignores = true
warn_no_return = true
warn_unreachable = true
strict_equality = true

[tool.pylint]
max-line-length = 100
disable = ["missing-module-docstring"]

[tool.pytest.ini_options]
testpaths = ["tests"]
addopts = "--strict-markers --cov=src --cov-report=html --cov-report=term-missing"

[tool.vulture]
min_confidence = 80
exclude = ["tests/", "venv/", ".venv/"]
```

### Pre-commit Hooks (.pre-commit-config.yaml)
```yaml
repos:
  - repo: https://github.com/psf/black
    rev: 24.1.1
    hooks:
      - id: black
  - repo: https://github.com/PyCQA/isort
    rev: 5.13.2
    hooks:
      - id: isort
  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v0.2.1
    hooks:
      - id: ruff
        args: [--fix]
  - repo: https://github.com/pre-commit/mirrors-mypy
    rev: v1.8.0
    hooks:
      - id: mypy
        additional_dependencies: [types-all]
```

## Design Patterns & Principles

### Single Responsibility Principle (SRP)
Each class/module has **one reason to change**.
```python
# ✗ Bad: Multiple responsibilities
class UserManager:
    def create_user(self, data): ...
    def validate_email(self, email): ...
    def send_welcome_email(self, user): ...
    def log_activity(self, user, action): ...

# ✓ Good: Clear separation
class UserRepository:
    async def create(self, user: User) -> User: ...

class EmailValidator(Protocol):
    def validate(self, email: str) -> bool: ...

class WelcomeEmailService:
    def __init__(self, email_client: EmailClient):
        self.email_client = email_client
    
    async def send(self, user: User) -> None: ...

class ActivityLogger:
    async def log(self, user_id: str, action: str) -> None: ...
```

### Dependency Injection (DI)
Pass dependencies explicitly; avoid global state and tight coupling.
```python
# ✗ Bad: Tight coupling, hard to test
class UserService:
    def __init__(self):
        self.db = Database()
        self.cache = Redis()

# ✓ Good: DI via constructor
class UserService:
    def __init__(
        self,
        repository: UserRepository,
        cache: CacheProvider,
        logger: Logger,
    ):
        self.repository = repository
        self.cache = cache
        self.logger = logger
```

### Interface Segregation (Protocols)
Define narrow, focused interfaces instead of fat base classes.
```python
from typing import Protocol

class Persistence(Protocol):
    async def save(self, entity: Entity) -> None: ...
    async def load(self, id: str) -> Entity: ...

class Notifiable(Protocol):
    async def notify(self, message: str) -> None: ...

class UserService:
    def __init__(self, persistence: Persistence, notifier: Notifiable):
        self.persistence = persistence
        self.notifier = notifier
```

### Liskov Substitution Principle (LSP)
Subclasses must be substitutable without breaking behavior.
```python
# ✓ Good: Proper inheritance
class Repository(Protocol):
    async def get(self, id: str) -> Entity: ...

class SqlRepository:
    async def get(self, id: str) -> Entity: ...

class CachedRepository:
    def __init__(self, sql_repo: Repository, cache: Cache):
        self.repo = sql_repo
        self.cache = cache
    
    async def get(self, id: str) -> Entity:
        # Works identically to parent
        ...
```

## Type Hints & Type Safety

### Mandatory Practices
1. **All function signatures must have type hints** (including return types).
2. **Use `typing` module** for complex types: `Union`, `Optional`, `List`, `Dict`, `Protocol`.
3. **Avoid `Any`** unless absolutely unavoidable; use `TypeVar` for generics.
4. **Use `Protocol`** for structural subtyping and interface contracts.

```python
from typing import Protocol, TypeVar, Generic, Optional
from dataclasses import dataclass

T = TypeVar('T')

class Repository(Protocol[T]):
    async def get(self, id: str) -> Optional[T]: ...
    async def save(self, entity: T) -> T: ...

@dataclass
class User:
    id: str
    email: str
    
    def validate_email(self) -> bool:
        """Return True if email is valid."""
        return "@" in self.email

class UserService:
    def __init__(self, repo: Repository[User]):
        self.repo: Repository[User] = repo
    
    async def get_user(self, user_id: str) -> Optional[User]:
        return await self.repo.get(user_id)
    
    async def register_user(self, email: str) -> User:
        user = User(id="123", email=email)
        return await self.repo.save(user)
```

## Code Organization & Naming

### Module & File Naming
- **snake_case** for files and modules: `user_service.py`, `email_validator.py`
- **PascalCase** for classes: `UserService`, `EmailValidator`
- **UPPER_CASE** for constants: `MAX_RETRIES = 3`, `DEFAULT_TIMEOUT = 30`

### Class Organization
```python
class MyClass:
    """Docstring explaining the class."""
    
    # Class variables
    DEFAULT_VALUE: int = 10
    
    def __init__(self, param1: str, param2: int) -> None:
        """Initialize the instance."""
        self.param1 = param1
        self.param2 = param2
    
    @property
    def computed_value(self) -> int:
        """Computed properties after __init__."""
        return self.param2 * 2
    
    def public_method(self) -> str:
        """Public interface method."""
        return self._private_helper()
    
    def _private_helper(self) -> str:
        """Internal helper (name prefixed with _)."""
        return self.param1
```

### Import Organization (per PEP 8)
```python
# 1. Standard library
import asyncio
import os
from pathlib import Path
from typing import Optional, Protocol

# 2. Third-party
import pydantic
from fastapi import FastAPI

# 3. Local application
from src.core.interfaces import Repository
from src.models.user import User
from src.services.user_service import UserService
```

## Async & Concurrency

- **Default to async**: Use `async def` and `await` for I/O-bound operations.
- **Avoid blocking**: Never use `.sleep()` in async code; use `asyncio.sleep()`.
- **Context managers**: Use `async with` for resource cleanup.
- **Type hints**: Always annotate async functions with `Awaitable` or `Coroutine` when needed.

```python
import asyncio
from typing import AsyncIterator

async def fetch_data(url: str) -> dict:
    """Async function for I/O-bound operation."""
    await asyncio.sleep(1)  # Simulate I/O
    return {"data": "result"}

async def process_items(items: list[str]) -> AsyncIterator[str]:
    """Async generator."""
    for item in items:
        await asyncio.sleep(0.1)
        yield item.upper()

async def main() -> None:
    result = await fetch_data("http://example.com")
    async for processed in process_items(["a", "b"]):
        print(processed)

if __name__ == "__main__":
    asyncio.run(main())
```

## Testing Requirements

### Test Structure
- **Unit tests**: Fast, isolated, no external dependencies.
- **Integration tests**: Test against real/test instances of external services.
- **Fixtures**: Use pytest fixtures for setup/teardown and reusability.

```python
# tests/unit/test_user_service.py
import pytest
from unittest.mock import AsyncMock
from src.services.user_service import UserService
from src.models.user import User

@pytest.fixture
async def mock_repository():
    repo = AsyncMock()
    repo.get = AsyncMock(return_value=User(id="1", email="test@example.com"))
    return repo

@pytest.mark.asyncio
async def test_get_user(mock_repository):
    service = UserService(repo=mock_repository)
    user = await service.get_user("1")
    assert user.email == "test@example.com"
    mock_repository.get.assert_called_once_with("1")
```

### Coverage Goals
- Minimum 80% code coverage for src/
- 100% coverage for critical paths (auth, payments, data validation)
- Use `pytest --cov=src --cov-report=term-missing` to identify gaps

## Documentation & Docstrings

### Docstring Format (Google Style)
```python
def process_users(users: list[User], batch_size: int = 10) -> dict[str, int]:
    """Process a list of users in batches.
    
    Args:
        users: List of User objects to process.
        batch_size: Number of users per batch (default: 10).
    
    Returns:
        A dictionary with keys 'processed' and 'failed' counts.
    
    Raises:
        ValueError: If batch_size is less than 1.
        
    Example:
        >>> users = [User(id="1", email="a@b.com"), ...]
        >>> result = process_users(users, batch_size=5)
        >>> result['processed']
        42
    """
    if batch_size < 1:
        raise ValueError("batch_size must be >= 1")
    # Implementation
    return {"processed": len(users), "failed": 0}
```

### Module-Level Docstrings
Every module should start with a docstring explaining its purpose:
```python
"""User management services.

This module provides high-level user operations including registration,
authentication, and profile management. It uses async patterns for
non-blocking I/O.
"""
```

## Error Handling & Logging

### Custom Exceptions
Define domain-specific exceptions for clarity.
```python
class UserError(Exception):
    """Base exception for user-related errors."""
    pass

class UserNotFoundError(UserError):
    """Raised when a user cannot be found."""
    pass

class InvalidEmailError(UserError):
    """Raised when email validation fails."""
    pass
```

### Logging
Use structured logging; avoid `print()` in production code.
```python
import logging
from typing import Optional

logger = logging.getLogger(__name__)

class UserService:
    async def get_user(self, user_id: str) -> Optional[User]:
        try:
            user = await self.repository.get(user_id)
            logger.info("User retrieved", extra={"user_id": user_id})
            return user
        except Exception as e:
            logger.error("Failed to retrieve user", exc_info=True, 
                        extra={"user_id": user_id})
            raise
```

## Configuration Management

### Use Environment-Based Config
```python
from dataclasses import dataclass
from os import getenv

@dataclass(frozen=True)
class Config:
    """Immutable configuration object."""
    db_url: str
    api_key: str
    debug: bool = False
    
    @classmethod
    def from_env(cls) -> "Config":
        return cls(
            db_url=getenv("DB_URL", ""),
            api_key=getenv("API_KEY", ""),
            debug=getenv("DEBUG", "false").lower() == "true",
        )
```

## Performance & Optimization

- **Avoid N+1 queries**: Load related data in batch operations.
- **Cache strategically**: Use Redis or in-memory caches for expensive operations.
- **Profile before optimizing**: Use `cProfile` or `py-spy` to identify bottlenecks.
- **Use generators**: For large datasets, prefer generators over lists.

```python
# ✗ Bad: N+1 queries
users = await repository.get_all()
for user in users:
    posts = await post_repo.get_by_user_id(user.id)  # 1000 queries!

# ✓ Good: Batch loading
users = await repository.get_all()
user_ids = [u.id for u in users]
posts_by_user = await post_repo.get_by_user_ids(user_ids)  # 1 query
```

## Security Best Practices

- **Secrets**: Never commit `.env` or secrets; use environment variables.
- **Input validation**: Always validate and sanitize user input.
- **SQL injection**: Use parameterized queries; never string-format SQL.
- **Dependency security**: Run `pip audit` regularly; use dependabot.

```python
# ✗ Bad: SQL injection risk
query = f"SELECT * FROM users WHERE email = '{email}'"

# ✓ Good: Parameterized query
query = "SELECT * FROM users WHERE email = %s"
cursor.execute(query, (email,))
```

## Linting & Code Review Checklist

When AI generates code or you review it, verify:
- ✓ All functions have type hints
- ✓ No cyclomatic complexity > 10
- ✓ No function length > 30 lines
- ✓ No file length > 300 lines
- ✓ All public APIs have docstrings
- ✓ No `print()` statements (use logging)
- ✓ No global state or singletons
- ✓ Tests pass with `pytest --cov=src`
- ✓ `black`, `isort`, `mypy --strict`, `pylint` all pass
- ✓ `vulture` reports no unused code (80%+ confidence)
- ✓ No hardcoded secrets or credentials

  ## Non negotiables

  - *End of the day, we always like to have fun, so start with an amazing code comment that is funny and entertaining to kick off any brand new Python file that's created and anytime you refactor a file. That's when I want you to throw an emoji in there, but when you're creating a brand new file, never throw an emoji in there.*
