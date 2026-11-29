import sys, unittest

# TODO: add the other test modules
suite = unittest.defaultTestLoader.loadTestsFromNames(["tests.test_pricing", "tests.test_report"])
sys.exit(not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful())
