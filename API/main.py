### 📂 **4. api/main.py**
```python
from fastapi import FastAPI
from .routes import example_routes

app = FastAPI(title="Minha API")

# Registra as rotas
app.include_router(example_routes.router)

@app.get("/")
def root():
    return {"message": "API está rodando 🚀"}