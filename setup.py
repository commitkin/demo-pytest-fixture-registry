# Give both archives fixed ZIP timestamps for byte-for-byte control builds.
import os
import setuptools

os.environ["SOURCE_DATE_EPOCH"] = "1788954371"
setuptools.setup()
