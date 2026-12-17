import unittest

from sqli_bench.auditor import audit_sql_parameterization


class TestSqliBench(unittest.TestCase):
    def test_accepts_parameterized_and_rejects_fstring_sql(self):
        bad = 'cursor.execute(f"SELECT * FROM users WHERE id = {uid}")'
        self.assertFalse(audit_sql_parameterization(bad)["safe"])

        good = 'cursor.execute("SELECT * FROM users WHERE id = ?", (uid,))'
        self.assertTrue(audit_sql_parameterization(good)["safe"])


if __name__ == "__main__":
    unittest.main()
