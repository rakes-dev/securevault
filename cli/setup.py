from setuptools import setup, find_packages

setup(
    name="securevault-cli",
    version="0.1.0",
    packages=find_packages(),
    install_requires=["typer", "cryptography", "httpx"],
    entry_points={"console_scripts": ["vault=vault.main:app"]},
)
