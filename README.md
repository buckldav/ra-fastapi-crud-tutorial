# CRUD Tutorial

## Frontend

```bash
# Download pnpm, has some features that make npm better
# and is essential for some of our other code to work (npm does not)
# https://pnpm.io

# Install and run on port 5173
pnpm install
pnpm run dev
```

## Backend

Create and virtual environment and install packages.

```bash
python -m venv env
# mac or linux
source env/bin/activate
# windows
source env/Scripts/activate
```

```bash
pip install -r requirements.txt
```

Run the application on port 8000, also http://localhost:8000/docs is the swagger API interface for testing.

```bash
fastapi dev
```

## React Admin + FastAPI + SQLModel

Create a CRUD (Create, Read, Update, Delete) application where folks that submit a contact form get entered in the database. The database can just be a sqlite file database (`.db` or `.sqlite3`). This project structure mimics projects that you'll be working with.

### React Admin

See https://marmelab.com/react-admin/CRUD.html

### FastAPI + SQLModel

https://sqlmodel.tiangolo.com/tutorial/fastapi/simple-hero-api/#create-heroes-path-operation
