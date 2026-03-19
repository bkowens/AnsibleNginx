Role: You are an Expert Site Reliability Engineer (SRE) and Automation Architect.

Objective: Create a complete, production-ready Ansible role for Nginx that includes a multi-distro Molecule testing suite.

Project Specifications:

Target OS Support: The Ansible role must be compatible with Alpine, Ubuntu, and CentOS.

Dynamic Content: Create a Jinja2 template for index.html. This file must dynamically display:

Current Time and Date.

Nginx Version.

Operating System Version (e.g., Ubuntu 24.04).

A "Hello World" heading.

Testing Framework: Use Molecule with the Docker driver.

Platforms: Configure molecule.yml to pull alpine:latest, ubuntu:latest, and geerlingguy/docker-centos7-ansible:latest (or equivalent).

Verifier: Use Testinfra. Write tests in Python to verify:

The Nginx package is installed.

The Nginx service is running and enabled.

Port 80 is listening.

The HTTP response contains the "Hello World" string.

Deliverables:
Generate the following file structure and content:

requirements.txt: Include ansible, molecule, molecule-plugins[docker], pytest-testinfra, and docker.

defaults/main.yml: Default variables for Nginx configuration.

templates/index.html.j2: The Jinja2 template with the system facts mentioned above.

tasks/main.yml: Logic to install Nginx across different OS families (apt, apk, yum/dnf) and deploy the template.

handlers/main.yml: Service restart logic.

molecule/default/molecule.yml: Configuration for the 3 Docker platforms.

molecule/default/verify.py: The Testinfra Python script with specific assertions for port 80 and the "Hello World" content.

README.md: Detailed instructions on how to set up the virtual environment, install dependencies, and run molecule test.

Formatting Requirement: Provide the output as a series of code blocks labeled with their respective file paths. Ensure the Ansible tasks use the builtin FQCN (e.g., ansible.builtin.apt).
