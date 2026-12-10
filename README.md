# Infrastructure Automation and High Availability Lab

A hands-on infrastructure engineering project that demonstrates infrastructure provisioning, configuration management, containerized application deployment, load balancing, application failover, monitoring, and database backup and recovery.

## Project Overview

This project builds a local infrastructure environment using VirtualBox, Vagrant, Docker, Terraform, Ansible, HAProxy, Prometheus, Grafana, and PostgreSQL.

The main application is an Employee Management System built with Flask. Two application instances run behind an HAProxy load balancer and share a PostgreSQL database.

The environment also includes infrastructure monitoring, a Terraform-managed Nginx demonstration, and an Ubuntu virtual machine configured using Ansible.

**Environment:** Local virtualized lab (Windows host and Ubuntu VM).

**Cloud deployment:** This project does not currently deploy resources to AWS, Azure, or another public cloud.


## Architecture

```text
                    User / Browser
                          |
                          v
                    HAProxy
                  Load Balancer
                          |
                 -----------------
                 |               |
                 v               v
           Employee App 1   Employee App 2
              Flask            Flask
                 |               |
                 -----------------
                          |
                          v
                    PostgreSQL
                       Database

       Monitoring:
       Prometheus --> Application Metrics
            |
            v
          Grafana

       Infrastructure:
       Terraform --> Docker Network and Nginx Demo
       Vagrant   --> Ubuntu Virtual Machine
       Ansible   --> Nginx Configuration
```

## Technology Stack

| Technology | Purpose |
|---|---|
| VirtualBox | Local virtual machine infrastructure |
| Vagrant | Virtual machine lifecycle management |
| Ubuntu Server | Linux environment |
| Ansible | Configuration management |
| Terraform | Infrastructure provisioning |
| Docker | Application and service containers |
| Flask | Employee Management application |
| PostgreSQL | Relational database |
| HAProxy | Load balancing and application health checks |
| Prometheus | Metrics collection |
| Grafana | Monitoring dashboards |
| Git and GitHub | Version control and project hosting |
| GitHub Actions | Continuous integration and automated validation |

## Implemented Features

### 1. Virtual Machine Provisioning
- Created an Ubuntu virtual machine using Vagrant and VirtualBox.
- Configured VM memory, CPU, hostname, and forwarded ports.
- Used SSH to access the Ubuntu environment.

### 2. Linux Configuration Management
- Installed and configured Nginx using an Ansible playbook.
- Enabled the UFW firewall.
- Configured firewall rules for SSH and HTTP.
- Hardened SSH by disabling root login and password authentication.

### 3. Containerized Application
- Built a Flask-based Employee Management application.
- Created a Docker image for the application.
- Deployed two application containers.
- Connected both application instances to a shared PostgreSQL database.
- Used environment variables for database credentials.

### 4. Load Balancing and Application Failover
- Configured HAProxy using a round-robin balancing strategy.
- Enabled HTTP health checks for application instances.
- Verified that requests were distributed across both instances.
- Tested application failover by stopping one application container.
- Confirmed that HAProxy continued serving requests through the healthy instance.

### 5. Infrastructure Monitoring
- Configured Prometheus to scrape application metrics.
- Exposed Flask application metrics through the `/metrics` endpoint.
- Connected Grafana to Prometheus.
- Created an Infrastructure Monitoring Dashboard with:
  - Successful HTTP request count
  - Application request rate
  - Application instance availability
  - Application memory usage
- Verified monitoring results during normal operation and application failure.

### 6. Infrastructure Provisioning with Terraform
- Configured the Terraform Docker provider.
- Provisioned a separate Docker network.
- Managed an Nginx container through Terraform.
- Verified provisioning using Terraform state and browser access.

**Scope note:** Terraform currently manages a separate Nginx demonstration and monitoring network. It does not provision the main employee application stack.

### 7. Database Backup and Recovery
- Created a PostgreSQL database backup using `pg_dump`.
- Restored the backup into a separate test database using `pg_restore`.
- Verified the restored employee records.
- Confirmed that the original database remained unchanged.

### 8. Continuous Integration with GitHub Actions
- Created a GitHub Actions workflow triggered by pushes and pull requests targeting the `main` branch.
- Configured Python 3.10 in the CI environment.
- Automated application dependency installation.
- Added Python syntax validation using `py_compile`.
- Successfully executed and verified the workflow on GitHub Actions.

## Verification and Testing

The following scenarios have been manually verified:

| Test | Result |
|---|---|
| Ubuntu VM provisioning | Successful |
| Ansible Nginx configuration | Successful |
| UFW firewall configuration | Verified |
| SSH hardening | Verified |
| Docker application deployment | Successful |
| PostgreSQL connectivity | Successful |
| HAProxy load balancing | Verified |
| Application failover | Verified |
| Prometheus metrics collection | Verified |
| Grafana dashboard | Verified |
| Terraform Nginx provisioning | Successful |
| PostgreSQL backup and restore | Successful |
| GitHub Actions CI workflow | Passed |

## Application and Service Endpoints

| Service | Local URL |
|---|---|
| Employee Management System | http://localhost:8081 |
| Application Instance 1 | http://localhost:5001 |
| Application Instance 2 | http://localhost:5002 |
| Prometheus | http://localhost:9090 |
| Grafana | http://localhost:3000 |
| Terraform-managed Nginx | http://localhost:8082 |
| Ubuntu Nginx demonstration | http://localhost:8080 |

These endpoints are available when their corresponding local services are running.

## Repository Structure

```text
infrastructure-automation-ha-lab/
|
|-- .github/
|   |-- workflows/
|       |-- ci.yml
|
|-- ansible/
|   |-- inventory/
|   |   |-- hosts.ini
|   |
|   |-- playbooks/
|       |-- install-nginx.yml
|
|-- employee-app/
|   |-- app.py
|   |-- Dockerfile
|   |-- requirements.txt
|
|-- haproxy/
|   |-- haproxy.cfg
|
|-- monitoring/
|   |-- prometheus.yml
|
|-- terraform/
|   |-- main.tf
|   |-- .terraform.lock.hcl
|
|-- Vagrantfile
|-- .gitignore
|-- README.md
```

## Security Considerations

- Database credentials are supplied through environment variables rather than hardcoded in the application source.
- Local environment files and Terraform state files are excluded through `.gitignore`.
- SSH root login and password authentication are disabled in the configured Ubuntu VM.
- UFW is configured with default-deny incoming traffic and explicit access rules.

This is an educational local lab, not a production security certification.

## Limitations

- The infrastructure runs locally and is not deployed to a public cloud.
- Application availability is demonstrated through two Flask instances behind HAProxy.
- The PostgreSQL database is shared by both application instances; database high availability is not implemented.
- The Flask application currently uses its built-in development server.
- Terraform manages a separate Nginx demonstration rather than the complete application infrastructure.
- GitHub Actions currently performs dependency installation and Python syntax validation, not full integration testing.

## Future Improvements

- Add automated application unit and integration tests.
- Add infrastructure architecture diagrams and test evidence.
- Extend infrastructure provisioning through Terraform.
- Improve application deployment with a production-grade WSGI server.
- Explore database high availability and cloud deployment.
