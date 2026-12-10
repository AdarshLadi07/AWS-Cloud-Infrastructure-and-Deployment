# EC2 and VPC
1. Review pricing; use a sandbox or eligible small Linux instance. Inspect the VPC, subnet and route table; choose a public subnet if testing a public web server.
2. Configure a security group allowing HTTP (80) and SSH (22) only from your own public IP. Use a key pair securely or an authorized browser-based connection.
3. Launch Amazon Linux 2023 with the following user data:
```bash
#!/bin/bash
dnf install -y httpd
systemctl enable --now httpd
printf '<h1>AWS EC2 Lab</h1><p>Web server running.</p>' > /var/www/html/index.html
```
4. Visit the instance public IPv4 address over HTTP from your allowed IP. If it fails, check instance status, routes, security group and Apache service.
5. Optionally copy website/index.html to /var/www/html/index.html using your authorized SSH connection.
6. Capture redacted evidence of the page and instance status. Terminate the instance, remove unused volumes and release any allocated Elastic IP. Check billing.
