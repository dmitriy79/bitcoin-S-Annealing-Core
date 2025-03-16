from setuptools import setup, find_packages

setup(
    name="bitcoin-puzzle-solver",
    version="0.1",
    packages=find_packages(),
    install_requires=[
        'multiprocessing-logging==0.3.4',
        'ecdsa==0.18.0',
        'base58==2.1.1',
    ]
) 