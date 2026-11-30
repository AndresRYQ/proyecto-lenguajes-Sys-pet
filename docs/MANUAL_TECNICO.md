# Manual técnico

El backend usa FastAPI, SQLAlchemy asíncrono, PostgreSQL y Alembic. La aplicación se divide en `models`, `schemas`, `services` y `routers`. El frontend usa React, React Router y Vite.

Para instalar y migrar:

```powershell
pip install -r backend/requirements-dev.txt
cd backend
alembic upgrade head
python seed_demo.py
uvicorn app.main:app --reload
```

La documentación OpenAPI está en `/docs`. El PDF de factura es demostrativo y no tiene validez tributaria.
