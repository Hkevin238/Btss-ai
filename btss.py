import mimetypes
import re
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone

app = FastAPI(title="BULINGA AI")

# Guha uburenganzira bwo gusoma amafoto n'izindi dosiye biri muri folder imwe
app.mount("/static", StaticFiles(directory="."), name="static")

# =========================================================
# GROQ & BUILT-IN AUTHENTICATION CONFIGURATION
# =========================================================
GROQ_API_KEY = os.environ.get("GROQ_API_KEY")
client = Groq(api_key=GROQ_API_KEY or "YOUR_GROQ_API_KEY")
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")
openai_client = OpenAI(api_key=OPENAI_API_KEY) if OPENAI_API_KEY else None

# SQLite is used for ordinary email/password authentication.
# Keep the database outside the publicly served static directory.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
AUTH_DB_PATH = os.environ.get(
    "AUTH_DB_PATH",
    os.path.abspath(os.path.join(BASE_DIR, "..", "bulinga_auth.db"))
)
os.makedirs(os.path.dirname(AUTH_DB_PATH) or ".", exist_ok=True)

PASSWORD_ITERATIONS = 310_000
SESSION_DAYS = 30
SESSION_COOKIE_NAME = "bulinga_session"


def get_auth_db():
    connection = sqlite3.connect(AUTH_DB_PATH, timeout=30)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_auth_database():
    with get_auth_db() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS users (
