import json
import logging
import time
from pathlib import Path

import azure.functions as func

from agent import analyze_meeting

logging.basicConfig(level=logging.INFO)

app = func.FunctionApp(http_auth_level=func.AuthLevel.FUNCTION)


@app.route(route="meeting-insight", methods=["POST"])
def meeting_insight(req: func.HttpRequest) -> func.HttpResponse:

    start = time.time()

    try:
        body = req.get_json()

        notes = body.get("meeting_notes")

        if not notes:
            return func.HttpResponse(
                json.dumps(
                    {
                        "error": "meeting_notes is required"
                    }
                ),
                status_code=400,
                mimetype="application/json"
            )

        logging.info("Meeting notes received.")

        result = analyze_meeting(notes)

        Path("outputs").mkdir(exist_ok=True)

        with open(
            "outputs/result.json",
            "w",
            encoding="utf-8"
        ) as f:
            json.dump(result, f, indent=4)

        logging.info(
            f"Completed in {time.time()-start:.2f} seconds"
        )

        return func.HttpResponse(
            json.dumps(result, indent=4),
            status_code=200,
            mimetype="application/json"
        )

    except Exception as e:

        logging.exception(e)

        return func.HttpResponse(
            json.dumps(
                {
                    "error": str(e)
                }
            ),
            status_code=500,
            mimetype="application/json"
        )