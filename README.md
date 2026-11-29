# Create and Activate a Virtual Environment
This keeps the project's packages separate from your system Python, so installing here can't break anything else.
## 1. Create
```bash
py -m venv .venv
```
## 2. Activate
```bash
.venv\Scripts\activate
```
## 3. Validate
```bash
python -m pip --version
```
# Install Dependencies
This ensures all third-party extension exists in your system.
```bash
python -m pip install -r requirements.txt
```
# Test
Run this command to validate test cases.
```bash
python -m unittest discover -s tests -v
```