import json
import random


def output_parser(tool_message):
    raw_content = tool_message.content
    parsed_data = json.loads(raw_content)

    results = parsed_data["results"]

    message = results[0]["content"] if results else None
    return message
