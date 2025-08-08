DATABASE_URL = "postgresql://postgres:password@host.docker.internal:5432/quickcart_order"

SECRET_KEY = "supersecretkey"  # same as Auth Service for JWT validation
ALGORITHM = "HS256"
PRODUCT_SERVICE_URL = "http://product_service:8000/products"  # service-to-service (will be used later with Docker Compose)
