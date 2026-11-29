import sys, unittest

# TODO: add the other test modules
suite = unittest.defaultTestLoader.loadTestsFromNames(["tests.test_totals"])
sys.exit(not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful())
