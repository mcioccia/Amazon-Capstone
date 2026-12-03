"""OpenAI Codex assisted. Educational purposes only; not investment advice.

No-network transport tests. All keys, replies and failures below are fabricated
software fixtures; they are not a real Purdue review or student experiment.
"""
import io
import json
import socket
import ssl
import unittest
from email.message import Message
from unittest.mock import Mock, patch
from urllib.error import HTTPError, URLError
from urllib.request import HTTPSHandler, Request

import ai_review


DUMMY_KEY = "dummy-not-a-real-api-key"


class FakeResponse(io.BytesIO):
    def __init__(self, content, content_type="application/json"):
        super().__init__(content)
        self.headers = Message()
        self.headers["Content-Type"] = content_type
        self.status = 200

    def getcode(self):
        return self.status

    def geturl(self):
        return ai_review.API + "/models"


class PurdueConnectionTests(unittest.TestCase):
    def opener_with(self, value, content_type="application/json", raw=False):
        content = value if raw else json.dumps(value).encode("utf-8")
        opener = Mock()
        opener.open.return_value = FakeResponse(content, content_type)
        return opener

    def assert_safe_failure(self, failure, expected_fragment):
        opener = Mock()
        opener.open.side_effect = failure
        with patch.object(ai_review, "build_opener", return_value=opener):
            with self.assertRaises(ValueError) as caught:
                ai_review.request_json("/models", DUMMY_KEY)
        message = str(caught.exception)
        self.assertIn(expected_fragment.lower(), message.lower())
        self.assertNotIn(DUMMY_KEY, message)

    def test_models_are_real_nonempty_ids_deduplicated(self):
        opener = self.opener_with({"data": [
            {"id": "z-model"}, {"id": "a-model"}, {"id": "z-model"},
            {"id": ""}, {"id": 1}, {}, None,
        ]})
        with patch.object(ai_review, "build_opener", return_value=opener):
            self.assertEqual(ai_review.available_models(DUMMY_KEY),
                             ["a-model", "z-model"])
        self.assertEqual(opener.open.call_count, 1)

    def test_authorized_get_has_correct_destination_and_cleaned_key(self):
        opener = self.opener_with({"data": [{"id": "test-model"}]})
        with patch.object(ai_review, "build_opener", return_value=opener):
            ai_review.request_json("/models", "  " + DUMMY_KEY + "  ")
        request = opener.open.call_args.args[0]
        self.assertEqual(request.full_url,
                         "https://genai.rcac.purdue.edu/api/models")
        self.assertEqual(request.get_method(), "GET")
        self.assertEqual(request.get_header("Authorization"),
                         "Bearer " + DUMMY_KEY)
        self.assertEqual(opener.open.call_args.kwargs["timeout"], 45)

    def test_chat_request_preserves_json_and_has_longer_timeout(self):
        opener = self.opener_with({"choices": [{"message": {"content": "test"}}]})
        body = {"model": "test-model", "stream": False,
                "messages": [{"role": "user", "content": "Fixture prompt"}]}
        with patch.object(ai_review, "build_opener", return_value=opener):
            reply = ai_review.request_json("/chat/completions", DUMMY_KEY, body)
        request = opener.open.call_args.args[0]
        self.assertEqual(request.get_method(), "POST")
        self.assertEqual(json.loads(request.data), body)
        self.assertEqual(reply["choices"][0]["message"]["content"], "test")
        self.assertEqual(opener.open.call_args.kwargs["timeout"], 120)

    def test_tls_context_requires_certificate_and_hostname_verification(self):
        opener = self.opener_with({"data": [{"id": "test-model"}]})
        with patch.object(ai_review, "build_opener", return_value=opener) as build:
            ai_review.request_json("/models", DUMMY_KEY)
        handlers = build.call_args.args
        https = next(item for item in handlers if isinstance(item, HTTPSHandler))
        self.assertEqual(https._context.verify_mode, ssl.CERT_REQUIRED)
        self.assertTrue(https._context.check_hostname)
        self.assertTrue(any(isinstance(item, ai_review.NoRedirects)
                            for item in handlers))

    def test_redirect_handler_never_returns_request_carrying_credentials(self):
        original = Request(ai_review.API + "/models",
                           headers={"Authorization": "Bearer " + DUMMY_KEY})
        for destination in ("https://other.example/login",
                            "http://genai.rcac.purdue.edu/api/models",
                            "https://genai.rcac.purdue.edu/login"):
            with self.subTest(destination=destination):
                with self.assertRaises(HTTPError):
                    ai_review.NoRedirects().redirect_request(
                        original, None, 302, "Found", Message(), destination)

    def test_invalid_keys_fail_before_network(self):
        for key in (None, "", "  ", 123, b"abc", "abc def", "abc\nxyz",
                    "abc\txyz", "abc\u00e9"):
            with self.subTest(key_type=type(key).__name__):
                with patch.object(ai_review, "build_opener") as build:
                    with self.assertRaises(ValueError):
                        ai_review.request_json("/models", key)
                    build.assert_not_called()

    def test_http_statuses_are_actionable_and_do_not_echo_response_body(self):
        for code in (401, 403, 429, 500):
            with self.subTest(code=code):
                failure = HTTPError(ai_review.API + "/models", code,
                                    DUMMY_KEY, Message(),
                                    io.BytesIO(DUMMY_KEY.encode()))
                self.assert_safe_failure(failure, str(code))

    def test_certificate_failure_is_distinct_and_secret_safe(self):
        failure = URLError(ssl.SSLCertVerificationError(1, DUMMY_KEY))
        self.assert_safe_failure(failure, "certificate")

    def test_dns_failure_is_distinct_and_secret_safe(self):
        failure = URLError(socket.gaierror(-2, DUMMY_KEY))
        self.assert_safe_failure(failure, "connection")

    def test_timeouts_are_distinct_and_secret_safe(self):
        for failure in (TimeoutError(DUMMY_KEY), URLError(TimeoutError(DUMMY_KEY))):
            with self.subTest(wrapped=isinstance(failure, URLError)):
                self.assert_safe_failure(failure, "timed out")

    def test_html_is_not_accepted_as_a_models_response(self):
        opener = self.opener_with(b"<html>Sign in " + DUMMY_KEY.encode()
                                 + b"</html>", "text/html", raw=True)
        with patch.object(ai_review, "build_opener", return_value=opener):
            with self.assertRaises(ValueError) as caught:
                ai_review.available_models(DUMMY_KEY)
        self.assertNotIn(DUMMY_KEY, str(caught.exception))
        self.assertIn("html", str(caught.exception).lower())

    def test_malformed_json_is_not_accepted_or_echoed(self):
        opener = self.opener_with(("{" + DUMMY_KEY).encode(), raw=True)
        with patch.object(ai_review, "build_opener", return_value=opener):
            with self.assertRaises(ValueError) as caught:
                ai_review.available_models(DUMMY_KEY)
        self.assertNotIn(DUMMY_KEY, str(caught.exception))
        self.assertIn("json", str(caught.exception).lower())

    def test_json_null_refuses_instead_of_reporting_connection_success(self):
        opener = self.opener_with(None)
        with patch.object(ai_review, "build_opener", return_value=opener):
            with self.assertRaises(ValueError) as caught:
                ai_review.available_models(DUMMY_KEY)
        self.assertIn("null", str(caught.exception).lower())

    def test_error_and_wrong_shapes_are_not_model_lists(self):
        for value in ({"error": DUMMY_KEY}, {"data": None},
                      {"data": {}}, {"data": "model"}, [], "model",
                      {"data": []}, {"data": [{"id": ""}]}):
            with self.subTest(shape=type(value).__name__):
                opener = self.opener_with(value)
                with patch.object(ai_review, "build_opener", return_value=opener):
                    with self.assertRaises(ValueError) as caught:
                        ai_review.available_models(DUMMY_KEY)
                self.assertNotIn(DUMMY_KEY, str(caught.exception))


if __name__ == "__main__":
    print(ai_review.NOTICE)
    unittest.main()
