import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tickets'))
from ticket_client import validate_config,Concert
class TicketTests(unittest.TestCase):
    def test_sample_config(self):
        import json
        config=json.loads((Path(__file__).resolve().parents[1]/'tickets/config.example.json').read_text())
        validate_config(config)
    def test_invalid_priority(self):
        with self.assertRaises(ValueError):validate_config({'sess':[0]})
    def test_order_submission_is_manual(self):
        client=Concert([1],[1],[],'example',1,'https://www.damai.cn/','https://detail.damai.cn/')
        client.status=3
        client.check_order()
        self.assertEqual(client.status,6)
