import sys, unittest

suite = unittest.defaultTestLoader.loadTestsFromNames(
    ["tests.test_pricing", "tests.test_report"]
)
sys.exit(not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful())
