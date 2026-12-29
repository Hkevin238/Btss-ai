import os
from openai import OpenAI
from fastapi import FastAPI, Request, UploadFile, File, Form
from fastapi.responses import HTMLResponse, JSONResponse, StreamingResponse
from fastapi import HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from groq import Groq
import urllib.parse
import urllib.request
import json
import random
import sqlite3
import hashlib
import hmac
import secrets
from io import BytesIO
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
