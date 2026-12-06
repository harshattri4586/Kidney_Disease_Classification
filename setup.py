import setuptools

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()

__version__ = "0.0.0"

REPO_NAME = "Kidney_Disease_Classification"
GITHUB_USER_NAME = "harshattri4586"
SRC_REPO = "cnnClassifier"
AUTHOR_EMAIL = "harshzaat@gmail.com"

setuptools.setup(
    name=SRC_REPO,
    version=__version__,
    author=GITHUB_USER_NAME,
    author_email=AUTHOR_EMAIL,
    description="A small python package for CNN app",
    long_description=long_description,
    long_description_content_type= "text/markdown",
    url=f"https://github.com/{GITHUB_USER_NAME}/{REPO_NAME}",

)