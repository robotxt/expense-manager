# flake8: noqa:E501
import os
import json
from openai import OpenAI
from pydantic import BaseModel
from .constants import prompt_v1

openai_api_key = os.getenv("OPENAI_API_KEY")


class AIHelper:
    def __init__(self):
        self._connect_attempts = 1
        self._max_attempts = 3
        self.client = self.get_client()

    def get_client(self) -> OpenAI:
        """Get or create the OpenAI client."""

        while self._connect_attempts < self._max_attempts:
            try:
                client = OpenAI(
                    api_key=openai_api_key,
                    organization="org-SzS5xggj5sFW6ApdGkJ1Abth",
                )
                return client

            except Exception as e:
                self._connect_attempts += 1
                if self._connect_attempts >= self._max_attempts:
                    raise RuntimeError(
                        f"Failed to connect to OpenAI after {self._max_attempts} attempts: {str(e)}"
                    )
        raise RuntimeError(f"No OpenAI client available after {self._max_attempts} attempts")

    def extract_result(self, text: str, response_format_model: BaseModel) -> dict:
        instructions = prompt_v1.strip()
        content = f""" Data to analyze: {text}"""

        response = self.client.beta.chat.completions.parse(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": instructions},
                {"role": "user", "content": content},
            ],
            temperature=0.2,
            response_format=response_format_model,
        )

        results = json.loads(response.choices[0].message.content)
        print("results: ", results)
        return response_format_model(**results).model_dump()
