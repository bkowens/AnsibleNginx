"""Testinfra conftest.py for inventory configuration."""
import pytest


def pytest_addoption(parser):
    """Add custom testinfra options."""
    parser.addoption("--hosts", action="store", default="")


@pytest.fixture(scope="session")
def host(request):
    """Create host fixture for Docker container testing."""
    import subprocess
    import testinfra
    
    # Get the container name from environment or use default
    container_name = request.config.getoption("--hosts", default="instance-alpine")
    if not container_name or container_name == "all":
        container_name = "instance-alpine"
    
    # Connect via Docker
    return testinfra.get_host("docker://" + container_name + ":/bin/sh")
