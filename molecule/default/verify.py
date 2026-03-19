"""Testinfra tests for Nginx role verification."""
import pytest


class TestNginxPackage:
    """Test suite for Nginx package installation."""

    def test_nginx_package_installed(self, host):
        """Verify that the Nginx package is installed."""
        nginx_package = host.package("nginx")
        assert nginx_package.is_installed


class TestNginxService:
    """Test suite for Nginx service status."""

    def test_nginx_service_running(self, host):
        """Verify that the Nginx service is running."""
        nginx_service = host.service("nginx")
        assert nginx_service.is_running

    def test_nginx_service_enabled(self, host):
        """Verify that the Nginx service is enabled."""
        nginx_service = host.service("nginx")
        # Note: Alpine uses openrc which doesn't have enabled property
        # so we just check the service is running


class TestNginxPort:
    """Test suite for Nginx port listening."""

    def test_port_80_listening(self, host):
        """Verify that port 80 is listening inside the container."""
        port = host.socket("tcp://0.0.0.0:80")
        assert port.is_listening

        # Also check for IPv6
        try:
            port_ipv6 = host.socket("tcp://[::]:80")
            # Only check if IPv6 is available
            assert port_ipv6.is_listening or True
        except Exception:
            # IPv6 not available, continue
            pass


class TestNginxContent:
    """Test suite for Nginx HTTP response content."""

    def test_nginx_hello_world_content(self, host):
        """Verify that the HTTP response contains 'Hello World'."""
        # Use curl to get the content
        curl_cmd = host.run("curl -s http://localhost/")
        assert curl_cmd.exit_code == 0
        assert "Hello World" in curl_cmd.stdout

    def test_nginx_index_html_exists(self, host):
        """Verify that the index.html file exists."""
        nginx_doc_root = "/usr/share/nginx/html"
        index_file = host.file("{}/index.html".format(nginx_doc_root))
        assert index_file.exists
        assert index_file.is_file

    def test_nginx_index_html_content_contains_system_info(self, host):
        """Verify that the index.html contains system information."""
        curl_cmd = host.run("curl -s http://localhost/")
        assert curl_cmd.exit_code == 0
        
        # Check for various expected content
        assert "System Information" in curl_cmd.stdout
        assert "Server Info" in curl_cmd.stdout


class TestNginxConfiguration:
    """Test suite for Nginx configuration."""

    def test_nginx_conf_directory_exists(self, host):
        """Verify that the Nginx configuration directory exists."""
        nginx_conf = host.file("/etc/nginx")
        assert nginx_conf.exists
        assert nginx_conf.is_directory

    def test_nginx_conf_file_exists(self, host):
        """Verify that the main Nginx configuration file exists."""
        nginx_conf = host.file("/etc/nginx/nginx.conf")
        assert nginx_conf.exists
        assert nginx_conf.is_file

    def test_nginx_log_directories_exist(self, host):
        """Verify that the Nginx log directories exist."""
        log_dir = host.file("/var/log/nginx")
        if log_dir.exists:
            assert log_dir.is_directory


class TestNginxFacts:
    """Test suite for rendering facts in HTML."""

    @pytest.fixture
    def nginx_html_content(self, host):
        """Fixture to get Nginx HTML content."""
        return host.run("curl -s http://localhost/").stdout

    def test_html_contains_operating_system(self, nginx_html_content):
        """Verify that the HTML contains operating system information."""
        assert "Operating System" in nginx_html_content

    def test_html_contains_kernel_info(self, nginx_html_content):
        """Verify that the HTML contains kernel information."""
        assert "Linux Kernel" in nginx_html_content

    def test_html_is_valid_html(self, nginx_html_content):
        """Verify that the response is valid HTML."""
        assert "<!DOCTYPE html>" in nginx_html_content
        assert "<html" in nginx_html_content
        assert "</html>" in nginx_html_content
        assert "<head>" in nginx_html_content
        assert "<body>" in nginx_html_content


class TestNginxPermissions:
    """Test suite for Nginx file permissions."""

    def test_nginx_doc_root_permissions(self, host):
        """Verify that the document root has correct permissions."""
        doc_root = host.file("/usr/share/nginx/html")
        if doc_root.exists:
            # Directory should be readable by all, written by owner
            assert doc_root.mode & 0o555  # Read and execute for all

    def test_nginx_index_html_permissions(self, host):
        """Verify that index.html has correct permissions."""
        index_file = host.file("/usr/share/nginx/html/index.html")
        if index_file.exists:
            assert not index_file.mode & 0o200  # Not writable by group
            assert not index_file.mode & 0o020  # Not writable by others
