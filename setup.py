from setuptools import setup, find_packages

setup(
    name="sibawayh",
    version="1.0.0",
    description="Sovereign BPE-Free Classical Arabic Syntactic Translation Engine",
    author="Ihya Tafsir / AynEngine Computational Philology",
    url="https://github.com/ihyatafsir/sibawayh",
    packages=find_packages(),
    package_data={
        "sibawayh": ["data/roots.json.gz"]
    },
    include_package_data=True,
    entry_points={
        "console_scripts": [
            "sibawayh=sibawayh.cli:main",
        ],
    },
    python_requires=">=3.8",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: Apache Software License",
        "Operating System :: OS Independent",
        "Topic :: Text Processing :: Linguistic",
    ],
)
