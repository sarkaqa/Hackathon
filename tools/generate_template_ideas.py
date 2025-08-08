import sys
import os
import logging
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from shared.insight_template_repository import InsightTemplateRepository
from groq_client.insight_template_suggester import InsightTemplateSuggester

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing from environment.")

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
log_dir = Path("logs/template_suggestions")
log_dir.mkdir(parents=True, exist_ok=True)
log_path = log_dir / f"suggestions_{timestamp}.log"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(message)s",
    handlers=[
        logging.FileHandler(log_path),
        logging.StreamHandler()
    ]
)

existing_templates = InsightTemplateRepository.get_existing_templates()
event_types = InsightTemplateRepository.get_existing_event_types()

suggester = InsightTemplateSuggester()
suggestions = suggester.suggest_templates(existing_templates, event_types)

logging.info("Suggested Template Ideas:")
for line in suggestions:
    logging.info(f"- {line}")

logging.info(f"\n Suggestions saved to {log_path}")
