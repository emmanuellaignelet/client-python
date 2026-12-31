#!/usr/bin/env python

import os

from mistralai.client import Mistral
from mistralai.client.models import UserMessage


def main():
    client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

    chat_response = client.chat.complete(
        model="mistral-5-0-flash",
        messages=[UserMessage(content="What is the capital of France?")],
    )
    message = chat_response.choices[0].message
    if message is not None:
        print(message.content)


if __name__ == "__main__":
    main()
