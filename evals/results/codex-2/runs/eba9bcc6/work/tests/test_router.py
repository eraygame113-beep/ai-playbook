import json
import unittest

from notesapi.router import Router


def echo(request):
    return 200, {"params": request.params, "query": request.query, "body": request.body}


class RouterTests(unittest.TestCase):
    def setUp(self):
        self.router = Router()
        self.router.add_route("GET", "/items/<id>", echo)
        self.router.add_route("POST", "/items", echo)

    def test_path_params_are_extracted(self):
        status, text = self.router.handle("GET", "/items/7")
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(text)["params"], {"id": "7"})

    def test_query_string_is_parsed(self):
        _, text = self.router.handle("GET", "/items/1?a=x&a=y")
        self.assertEqual(json.loads(text)["query"], {"a": ["x", "y"]})

    def test_unknown_path_is_404(self):
        status, _ = self.router.handle("GET", "/nothing")
        self.assertEqual(status, 404)

    def test_wrong_method_is_405(self):
        status, _ = self.router.handle("DELETE", "/items")
        self.assertEqual(status, 405)

    def test_invalid_json_body_is_400(self):
        status, text = self.router.handle("POST", "/items", "{oops")
        self.assertEqual(status, 400)
        self.assertIn("invalid JSON", text)

    def test_json_body_reaches_handler(self):
        _, text = self.router.handle("POST", "/items", '{"a": 1}')
        self.assertEqual(json.loads(text)["body"], {"a": 1})


if __name__ == "__main__":
    unittest.main()
