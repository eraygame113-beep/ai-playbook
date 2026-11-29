import sys, unittest

suite = unittest.defaultTestLoader.discover("tests", top_level_dir=".")
sys.exit(not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful())
