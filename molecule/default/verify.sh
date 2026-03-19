#!/bin/bash
# Molecule verify script for Alpine Nginx testing
set -e

echo "========================================"
echo "Molecule Verify - Alpine Nginx Testing"
echo "========================================"

# Get container name from environment or use default
CONTAINER="${MOLECULE_INSTANCE_NAME:-instance-alpine}"

# Wait for container to be ready
sleep 2

echo ""
echo "1. Checking if nginx process is running..."
if docker exec "$CONTAINER" ps aux | grep -v grep | grep -q nginx; then
    echo "   ✓ nginx is running"
else
    echo "   ✗ nginx is NOT running"
    exit 1
fi

echo ""
echo "2. Checking if port 80 is listening..."
if docker exec "$CONTAINER" netstat -tlnp 2>/dev/null | grep -q ":80" || \
   docker exec "$CONTAINER" ss -tlnp 2>/dev/null | grep -q ":80"; then
    echo "   ✓ Port 80 is listening"
else
    echo "   ✗ Port 80 is NOT listening"
    exit 1
fi

echo ""
echo "3. Testing HTTP response..."
if curl -s --max-time 10 http://localhost:8081/ > /tmp/test_output.html 2>/dev/null; then
    echo "   ✓ HTTP request successful"
else
    echo "   ✗ HTTP request failed"
    exit 1
fi

echo ""
echo "4. Checking for 'Hello World' in response..."
if grep -q "Hello World" /tmp/test_output.html; then
    echo "   ✓ 'Hello World' found in response"
else
    echo "   ✗ 'Hello World' NOT found in response"
    cat /tmp/test_output.html
    exit 1
fi

echo ""
echo "5. Checking for operating system info..."
if grep -q "Operating System" /tmp/test_output.html; then
    echo "   ✓ Operating System info found"
else
    echo "   ✗ Operating System info NOT found"
    exit 1
fi

echo ""
echo "6. Checking for Linux Kernel info..."
if grep -q "Linux Kernel" /tmp/test_output.html; then
    echo "   ✓ Linux Kernel info found"
else
    echo "   ✗ Linux Kernel info NOT found"
    exit 1
fi

echo ""
echo "7. Checking nginx configuration directory..."
if docker exec "$CONTAINER" test -d /etc/nginx; then
    echo "   ✓ /etc/nginx directory exists"
else
    echo "   ✗ /etc/nginx directory NOT found"
    exit 1
fi

echo ""
echo "8. Checking nginx.conf exists..."
if docker exec "$CONTAINER" test -f /etc/nginx/nginx.conf; then
    echo "   ✓ /etc/nginx/nginx.conf exists"
else
    echo "   ✗ /etc/nginx/nginx.conf NOT found"
    exit 1
fi

echo ""
echo "9. Checking package installation..."
if docker exec "$CONTAINER" apk info nginx >/dev/null 2>&1; then
    echo "   ✓ nginx package is installed"
else
    echo "   ✗ nginx package is NOT installed"
    exit 1
fi

echo ""
echo "========================================"
echo "All verification tests PASSED! ✓"
echo "========================================"

# Clean up
rm -f /tmp/test_output.html
