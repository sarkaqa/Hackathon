import json
import logging
import os
from datetime import datetime

from dotenv import load_dotenv
from service.insight_sentence_service import InsightSentenceService
from logic.insight_logic_filter import InsightLogicFilter

def run_from_json(filepath: str):

    load_dotenv()


    main_log_path = "insight_generation.log"
    if not logging.getLogger().hasHandlers():
        logging.basicConfig(
            level=logging.INFO,
            format="%(asctime)s - %(levelname)s - %(message)s",
            handlers=[
                logging.StreamHandler(),
                logging.FileHandler(main_log_path, mode="a")
            ]
        )

    logging.info(f"Loading insight data from: {filepath}")
    try:
        with open(filepath, "r") as f:
            data = json.load(f)
    except Exception as e:
        logging.error(f"Failed to load JSON file '{filepath}': {e}")
        return

    if InsightLogicFilter.should_generate(data):
        service = InsightSentenceService()
        sentence = service.generate_sentence(data)


        logging.info("Generated sentence:\n" + sentence)


        os.makedirs("logs", exist_ok=True)
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        top_log_path = os.path.join("logs", f"insight_{timestamp}.log")
        with open(top_log_path, "w") as f:
            f.write(f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} - INFO - Generated sentence:\n{sentence}\n")

    else:
        logging.info("Logic condition not met. No sentence generated.")
