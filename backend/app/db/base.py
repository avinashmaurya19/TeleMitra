# Import all the models, so that Base has them before being
# imported by Alembic or the application
from app.db.session import Base  # noqa
# Models will be imported here as they are created
