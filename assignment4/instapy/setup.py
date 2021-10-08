from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="instapy",
    version="0.1.0",
    author="Iver Oknes",
    author_email="ivero@uio.no",
    description="A package for using filters on images",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.uio.no/IN3110/IN3110-ivero/tree/master/assignment4",
    project_urls={
        "Bug Tracker": "https://github.uio.no/IN3110/IN3110-ivero/issues",
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "Operating System :: OS Independent",
    ],
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    python_requires=">=3.6",
    install_requires=['opencv-python', 'numpy', 'numba'],
    scripts=['bin/instapy'],
)
