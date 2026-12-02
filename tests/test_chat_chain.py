import json
import os
import unittest
from pathlib import Path
from unittest.mock import patch

import httpx2
from langchain_core.messages import AIMessage
from langchain_core.runnables import RunnableLambda
from streamlit.testing.v1 import AppTest

from examples.chat_chain import ChatError, answer, live_model
from examples.sdk_chat import get_reply, read_api_key


class AnswerTest(unittest.TestCase):
    def test_live_request_uses_json_mode(self):
        expected = {"answer": "설명", "example": "명령"}
        raw_json = json.dumps(expected, ensure_ascii=False)
        response = {
            "id": "msg_test",
            "type": "message",
            "role": "assistant",
            "model": "claude-haiku-4-5",
            "content": [{"type": "text", "text": raw_json}],
            "stop_reason": "end_turn",
            "stop_sequence": None,
            "usage": {"input_tokens": 10, "output_tokens": 10},
        }
        with (
            patch.dict(os.environ, {"ANTHROPIC_API_KEY": "fixture-key"}, clear=True),
            patch("examples.sdk_chat.dotenv_values", return_value={}),
            patch.object(httpx2.Client, "send", autospec=True) as send,
        ):
            send.side_effect = lambda _, request, **kwargs: httpx2.Response(
                200, json=response, request=request
            )
            raw, parsed = answer(live_model(), "다음 질문", [("user", "첫 질문"), ("assistant", "첫 답")])

        send.assert_called_once()
        request = send.call_args.args[1]
        payload = json.loads(request.content)
        self.assertEqual(str(request.url), "https://api.anthropic.com/v1/messages")
        self.assertEqual(payload["model"], "claude-haiku-4-5")
        self.assertEqual(payload["output_config"]["format"], {
            "type": "json_schema",
            "schema": {
                "type": "object",
                "properties": {"answer": {"type": "string"}, "example": {"type": "string"}},
                "required": ["answer", "example"],
                "additionalProperties": False,
            },
        })
        self.assertEqual(payload["messages"], [
            {"role": "user", "content": "첫 질문"},
            {"role": "assistant", "content": "첫 답"},
            {"role": "user", "content": "다음 질문"},
        ])
        self.assertEqual(raw, raw_json)
        self.assertEqual(parsed, expected)

    def test_compares_one_model_response(self):
        raw_json = '{ "answer": "설명", "example": "명령" }'
        calls = []

        def reply(prompt):
            calls.append([message.text for message in prompt.to_messages()])
            return AIMessage(content=raw_json)

        raw, parsed = answer(RunnableLambda(reply), "다음 질문", [("user", "첫 질문")])

        self.assertEqual(raw, raw_json)
        self.assertEqual(parsed, {"answer": "설명", "example": "명령"})
        self.assertEqual(len(calls), 1)
        self.assertEqual(calls[0][1:], ["첫 질문", "다음 질문"])

    def test_distinguishes_json_syntax_and_fields(self):
        cases = [
            ('{"answer": "설명", "example": "명령"', "JSON 문법"),
            ('{"answer": "설명", "example": "명령", "extra": NaN}', "JSON 문법"),
            ('[]', "JSON 객체"),
            ('{"answer": "설명"}', "example"),
            ('{"answer": 42, "example": "명령"}', "answer"),
            ('{"answer": "설명", "example": " "}', "example"),
        ]
        for raw_json, error in cases:
            with self.subTest(raw_json=raw_json), self.assertRaisesRegex(ChatError, error):
                model = RunnableLambda(lambda _: AIMessage(content=raw_json))
                answer(model, "질문")

    def test_key_comes_from_project_dotenv_when_environment_is_empty(self):
        with (
            patch.dict(os.environ, {}, clear=True),
            patch("examples.sdk_chat.dotenv_values", return_value={"ANTHROPIC_API_KEY": " fixture-key "}) as dotenv,
        ):
            self.assertEqual(read_api_key(), "fixture-key")
        dotenv.assert_called_once_with(Path(__file__).resolve().parents[1] / ".env")

    def test_live_mode_reports_missing_key_before_sending(self):
        with (
            patch.dict(os.environ, {}, clear=True),
            patch("examples.sdk_chat.dotenv_values", return_value={}),
            patch.object(httpx2.Client, "send", side_effect=AssertionError("unexpected request")),
            self.assertRaisesRegex(ChatError, "ANTHROPIC_API_KEY"),
        ):
            live_model()

    def test_sdk_call_requires_key(self):
        with (
            patch.dict(os.environ, {}, clear=True),
            patch("examples.sdk_chat.dotenv_values", return_value={}),
            patch.object(httpx2.Client, "send", side_effect=AssertionError("unexpected request")),
            self.assertRaisesRegex(ChatError, "ANTHROPIC_API_KEY"),
        ):
            get_reply("질문")

    def test_app_opens_without_key_and_reports_missing_key_on_send(self):
        with (
            patch.dict(os.environ, {"ANTHROPIC_API_KEY": ""}),
            patch("examples.sdk_chat.dotenv_values", return_value={}),
            patch.object(httpx2.Client, "send", side_effect=AssertionError("unexpected request")),
        ):
            app_path = Path(__file__).resolve().parents[1] / "app.py"
            app = AppTest.from_file(str(app_path), default_timeout=20).run()
            self.assertFalse(app.exception)
            self.assertFalse(app.error)
            app.chat_input[0].set_value("가상환경은 왜 만드나요?").run()

        self.assertFalse(app.exception)
        self.assertTrue(app.error)
        self.assertIn("ANTHROPIC_API_KEY", app.error[0].value)
        self.assertEqual([message.name for message in app.chat_message], ["user"])
        self.assertEqual(app.session_state["messages"], [])
