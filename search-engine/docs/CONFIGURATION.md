# Configuration et Variables d'Environnement

## Variables d'Environnement (Optionnel)

Créez un fichier `.env` dans le répertoire `backend/` pour personnaliser la configuration :

```bash
# API Configuration
API_HOST=0.0.0.0
API_PORT=8000
API_RELOAD=True

# ChromaDB Configuration
CHROMA_DB_PATH=./chroma_db
COLLECTION_NAME=documents

# Model Configuration
EMBEDDING_MODEL=paraphrase-multilingual-MiniLM-L12-v2

# Document Processing
DEFAULT_CHUNK_SIZE=500
DEFAULT_OVERLAP=50
MAX_UPLOAD_SIZE=104857600  # 100MB

# CORS Configuration (Production)
CORS_ORIGINS=http://localhost:3000,https://votredomaine.com

# Logging
LOG_LEVEL=INFO
```

## Utilisation des Variables d'Environnement

Modifiez `backend/main.py` pour utiliser les variables :

```python
import os
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv()

# Configuration
API_HOST = os.getenv("API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("API_PORT", 8000))
CORS_ORIGINS = os.getenv("CORS_ORIGINS", "*").split(",")

# Appliquer CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Démarrer le serveur
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=API_HOST, port=API_PORT)
```

## Configuration pour le Développement

### backend/.env.development
```bash
API_HOST=localhost
API_PORT=8000
API_RELOAD=True
CORS_ORIGINS=*
LOG_LEVEL=DEBUG
```

## Configuration pour la Production

### backend/.env.production
```bash
API_HOST=0.0.0.0
API_PORT=8000
API_RELOAD=False
CORS_ORIGINS=https://votredomaine.com
LOG_LEVEL=WARNING
MAX_UPLOAD_SIZE=52428800  # 50MB
```

## Configuration Docker (Optionnel)

### Dockerfile
```dockerfile
FROM python:3.10-slim

WORKDIR /app

# Installer les dépendances système
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copier les fichiers
COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY backend/ .

# Créer les répertoires nécessaires
RUN mkdir -p chroma_db uploads

# Exposer le port
EXPOSE 8000

# Démarrer l'application
CMD ["python", "main.py"]
```

### docker-compose.yml
```yaml
version: '3.8'

services:
  backend:
    build: .
    ports:
      - "8000:8000"
    volumes:
      - ./chroma_db:/app/chroma_db
      - ./uploads:/app/uploads
    environment:
      - API_HOST=0.0.0.0
      - API_PORT=8000
      - CHROMA_DB_PATH=/app/chroma_db
    restart: unless-stopped

  frontend:
    image: nginx:alpine
    ports:
      - "3000:80"
    volumes:
      - ./frontend:/usr/share/nginx/html:ro
    depends_on:
      - backend
    restart: unless-stopped
```

### Démarrage avec Docker
```bash
# Build et démarrage
docker-compose up -d

# Vérifier les logs
docker-compose logs -f

# Arrêter
docker-compose down
```

## Configuration Nginx (Production)

### /etc/nginx/sites-available/search-engine
```nginx
server {
    listen 80;
    server_name votredomaine.com;

    # Frontend
    location / {
        root /var/www/search-engine/frontend;
        index index.html;
        try_files $uri $uri/ /index.html;
    }

    # API Backend
    location /api {
        rewrite ^/api(.*)$ $1 break;
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # WebSocket support (si nécessaire)
    location /ws {
        proxy_pass http://localhost:8000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
    }
}
```

### Avec SSL (Let's Encrypt)
```bash
# Installer certbot
sudo apt-get install certbot python3-certbot-nginx

# Obtenir le certificat
sudo certbot --nginx -d votredomaine.com

# Renouvellement automatique
sudo certbot renew --dry-run
```

## Configuration Systemd (Linux)

### /etc/systemd/system/search-engine.service
```ini
[Unit]
Description=Search Engine API
After=network.target

[Service]
Type=simple
User=www-data
WorkingDirectory=/var/www/search-engine/backend
Environment="PATH=/var/www/search-engine/backend/.venv/bin"
ExecStart=/var/www/search-engine/backend/.venv/bin/python main.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

### Commandes
```bash
# Activer le service
sudo systemctl enable search-engine

# Démarrer
sudo systemctl start search-engine

# Vérifier le statut
sudo systemctl status search-engine

# Voir les logs
sudo journalctl -u search-engine -f
```

## Monitoring et Logs

### Configuration de Logging
```python
import logging
from logging.handlers import RotatingFileHandler

# Configuration
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        RotatingFileHandler(
            'app.log',
            maxBytes=10485760,  # 10MB
            backupCount=5
        ),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)
```

## Sauvegardes

### Script de Sauvegarde ChromaDB
```bash
#!/bin/bash
# backup.sh

BACKUP_DIR="/backups/search-engine"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)

# Créer le répertoire de backup
mkdir -p "$BACKUP_DIR"

# Sauvegarder ChromaDB
tar -czf "$BACKUP_DIR/chroma_db_$TIMESTAMP.tar.gz" chroma_db/

# Garder seulement les 7 derniers backups
ls -t "$BACKUP_DIR"/chroma_db_*.tar.gz | tail -n +8 | xargs rm -f

echo "Backup completed: chroma_db_$TIMESTAMP.tar.gz"
```

### Cron Job pour Sauvegarde Automatique
```bash
# Éditer crontab
crontab -e

# Ajouter (backup quotidien à 2h du matin)
0 2 * * * /path/to/search-engine/backup.sh
```

## Performance Tuning

### Uvicorn avec Workers
```bash
# Production avec 4 workers
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

### Gunicorn
```bash
# Installer
pip install gunicorn

# Démarrer avec Gunicorn
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

## Sécurité

### Rate Limiting
```python
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

@app.post("/search")
@limiter.limit("10/minute")
async def search(request: Request, query: SearchQuery):
    # ...
```

### Validation des Fichiers
```python
ALLOWED_EXTENSIONS = {'.pdf', '.docx', '.txt', '.md'}
MAX_FILE_SIZE = 100 * 1024 * 1024  # 100MB

def validate_file(file: UploadFile):
    # Vérifier l'extension
    ext = Path(file.filename).suffix.lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(400, "Format non autorisé")
    
    # Vérifier la taille
    file.file.seek(0, 2)
    size = file.file.tell()
    file.file.seek(0)
    
    if size > MAX_FILE_SIZE:
        raise HTTPException(400, "Fichier trop volumineux")
```

## Métriques et Monitoring

### Prometheus (Optionnel)
```python
from prometheus_fastapi_instrumentator import Instrumentator

# Ajouter les métriques
Instrumentator().instrument(app).expose(app)

# Accessible sur /metrics
```

### Health Check
```python
@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "version": "1.0.0",
        "database": vector_store.get_collection_stats()
    }
```

## Configuration Frontend pour Production

### frontend/config.js
```javascript
// Configuration API
const config = {
    development: {
        apiUrl: 'http://localhost:8000'
    },
    production: {
        apiUrl: 'https://api.votredomaine.com'
    }
};

// Déterminer l'environnement
const environment = window.location.hostname === 'localhost' 
    ? 'development' 
    : 'production';

export const API_BASE_URL = config[environment].apiUrl;
```

---

**Note:** Ces configurations sont des exemples. Adaptez-les selon vos besoins spécifiques.
