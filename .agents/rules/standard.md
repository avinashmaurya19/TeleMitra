# Coding Standards & Conventions

## 📏 Code Style & Formatting

### Python
- Format with **Black** (line length 88) and lint with **Ruff**.
- Follow **PEP 8** naming conventions:
  - `snake_case` for functions, variables, and module names.
  - `PascalCase` for classes and Pydantic models.
  - `UPPER_SNAKE_CASE` for constants and environment variables.
- Type hints are required for all function arguments and return types.

### Dart / Flutter
- Adhere to the official Dart style guide and `analysis_options.yaml` (`flutter_lints`).
- Follow Dart naming conventions:
  - `lowerCamelCase` for variables, functions, parameters, and methods.
  - `UpperCamelCase` for classes, enums, typedefs, and widgets.
  - `lowercase_with_underscores` for file names and asset names.
- Always declare widget keys when appropriate and favor `const` constructors where possible.

---

## 📦 Conventional Commits
All git commits must follow the **Conventional Commits** specification:

```text
<type>(<scope>): <short summary>

[optional body]

[optional footer]
```

### Types:
- `feat`: A new feature (e.g., `feat(story): add chapter audio sync player`)
- `fix`: A bug fix (e.g., `fix(auth): resolve token refresh loop on expired session`)
- `docs`: Documentation changes (e.g., `docs(planning): update architecture diagrams`)
- `style`: Formatting, missing semi-colons, white-space changes (no production code change)
- `refactor`: Code refactoring without changing functionality or fixing bugs
- `test`: Adding or updating test cases
- `chore`: Build process, dependency updates, configuration adjustments

---

## 🛡️ Error Handling & API Responses
- All backend REST endpoints must return structured JSON errors using standard HTTP status codes:
  ```json
  {
    "detail": "Descriptive, child-safe error message",
    "error_code": "ERROR_CATEGORY_CODE"
  }
  ```
- All Flutter Dio calls must catch errors via `DioException` and map them into user-friendly UI messages via a custom `Failure` domain object.
