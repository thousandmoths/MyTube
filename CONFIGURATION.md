# MyTube Configuration Guide

This guide explains all configuration options available in MyTube.

## Quick Start

1. Copy the example configuration:
   ```bash
   cp .env.example .env
   ```

2. Edit `.env` with your preferred settings
3. Run `./setup.sh` or `docker-compose up -d`

## Configuration Variables

### APP_NAME
**Default:** `MyTube`  
**Description:** The application name displayed in the browser title and throughout the UI.

**Examples:**
```env
APP_NAME=MyTube
APP_NAME=Family Videos
APP_NAME=Kids Learning Hub
```

---

### BASE_URL
**Default:** `http://localhost:8080`  
**Description:** The complete URL that users will use to access the application. This is important for proper link generation.

**Examples:**

**Local access only:**
```env
BASE_URL=http://localhost:8080
```

**Access from local network:**
```env
BASE_URL=http://192.168.1.100:8080
```

**With custom domain:**
```env
BASE_URL=https://mytube.example.com
```

**Different port:**
```env
BASE_URL=http://localhost:3000
```

---

### EXTERNAL_PORT
**Default:** `8080`  
**Description:** The port on your host machine that users will connect to. This must match the port in BASE_URL.

**Examples:**

**Standard web port (requires sudo/root):**
```env
EXTERNAL_PORT=80
BASE_URL=http://localhost
```

**Custom port:**
```env
EXTERNAL_PORT=3000
BASE_URL=http://localhost:3000
```

**Behind reverse proxy with HTTPS:**
```env
EXTERNAL_PORT=443
BASE_URL=https://videos.example.com
```

---

### INTERNAL_PORT
**Default:** `5000`  
**Description:** The port Flask runs on inside the Docker container. Usually you don't need to change this.

**When to change:** Only if you have conflicts with other containers or specific networking requirements.

```env
INTERNAL_PORT=5000  # Usually keep this as is
```

---

### SECRET_KEY
**Default:** `your-secret-key-here-change-this`  
**Description:** Flask session encryption key. MUST be changed for production use.

**How to generate:**

```bash
# Option 1: Using OpenSSL
openssl rand -hex 32

# Option 2: Using Python
python3 -c "import secrets; print(secrets.token_hex(32))"

# Option 3: Using /dev/urandom
cat /dev/urandom | tr -dc 'a-zA-Z0-9' | fold -w 64 | head -n 1
```

**Example:**
```env
SECRET_KEY=a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6
```

---

### ADMIN_USERNAME
**Default:** `admin`  
**Description:** Username for admin panel login.

**Examples:**
```env
ADMIN_USERNAME=admin
ADMIN_USERNAME=parent
ADMIN_USERNAME=teacher
```

---

### ADMIN_PASSWORD
**Default:** `changeme`  
**Description:** Password for admin panel login. **MUST** be changed before deployment.

**Requirements:**
- Use a strong, unique password
- Minimum 12 characters recommended
- Mix of letters, numbers, and symbols

**Example:**
```env
ADMIN_PASSWORD=MySecureP@ssw0rd2024!
```

---

## Complete Configuration Examples

### Example 1: Basic Local Setup
Perfect for testing or single-computer use.

```env
APP_NAME=MyTube
BASE_URL=http://localhost:8080
EXTERNAL_PORT=8080
INTERNAL_PORT=5000
SECRET_KEY=generate-a-random-key-here
ADMIN_USERNAME=admin
ADMIN_PASSWORD=YourSecurePassword123!
```

**Access:** http://localhost:8080

---

### Example 2: Home Network Setup
Access from multiple devices on your local network.

```env
APP_NAME=Family Learning Center
BASE_URL=http://192.168.1.100:8080
EXTERNAL_PORT=8080
INTERNAL_PORT=5000
SECRET_KEY=generate-a-random-key-here
ADMIN_USERNAME=parent
ADMIN_PASSWORD=SecureParentPassword456!
```

**Setup Steps:**
1. Find your server's IP: `ip addr` or `hostname -I`
2. Update BASE_URL with your server's IP
3. Allow port in firewall: `sudo ufw allow 8080`
4. Access from any device: `http://YOUR_SERVER_IP:8080`

---

### Example 3: Custom Port
Run on a different port (e.g., port 3000).

```env
APP_NAME=MyTube
BASE_URL=http://localhost:3000
EXTERNAL_PORT=3000
INTERNAL_PORT=5000
SECRET_KEY=generate-a-random-key-here
ADMIN_USERNAME=admin
ADMIN_PASSWORD=CustomPort789!
```

**Access:** http://localhost:3000

---

### Example 4: Behind Reverse Proxy (Advanced)
For use with nginx, Traefik, or Caddy with SSL.

```env
APP_NAME=Educational Videos
BASE_URL=https://videos.example.com
EXTERNAL_PORT=8080
INTERNAL_PORT=5000
SECRET_KEY=generate-a-random-key-here
ADMIN_USERNAME=admin
ADMIN_PASSWORD=ProxyPassword321!
```

**Note:** Configure your reverse proxy to forward to `http://mytube:5000` or `http://localhost:8080`

---

## Applying Configuration Changes

### After Changing .env File

If you modify the `.env` file after the container is running:

```bash
# Stop the container
docker-compose down

# Start with new configuration
docker-compose up -d
```

### After Changing Code Files

If you modify any Python or template files:

```bash
# Rebuild and restart
docker-compose up -d --build
```

---

## Common Configuration Scenarios

### Scenario 1: Change Admin Password

1. Edit `.env`:
   ```env
   ADMIN_PASSWORD=NewSecurePassword
   ```

2. Restart container:
   ```bash
   docker-compose down
   docker-compose up -d
   ```

### Scenario 2: Change Port

1. Edit `.env`:
   ```env
   EXTERNAL_PORT=9000
   BASE_URL=http://localhost:9000
   ```

2. Restart:
   ```bash
   docker-compose down
   docker-compose up -d
   ```

### Scenario 3: Rename Application

1. Edit `.env`:
   ```env
   APP_NAME=Kids Educational Videos
   ```

2. Restart:
   ```bash
   docker-compose down
   docker-compose up -d
   ```

---

## Validation Checklist

Before deploying, verify:

- [ ] `SECRET_KEY` is changed from default
- [ ] `ADMIN_PASSWORD` is strong and changed from "changeme"
- [ ] `BASE_URL` matches `EXTERNAL_PORT`
- [ ] `EXTERNAL_PORT` is available (not used by another service)
- [ ] Firewall allows `EXTERNAL_PORT` if accessing from other devices
- [ ] `BASE_URL` is accessible from intended devices

---

## Troubleshooting Configuration Issues

### Problem: Can't access from browser
**Check:**
- Is `BASE_URL` correct?
- Does port in `BASE_URL` match `EXTERNAL_PORT`?
- Is container running? (`docker-compose ps`)
- Is firewall blocking the port?

### Problem: Can't login to admin panel
**Check:**
- Are credentials correct in `.env`?
- Did you restart after changing `.env`?
- Check logs: `docker-compose logs`

### Problem: Port already in use
**Solution:**
- Change `EXTERNAL_PORT` to an available port
- Update `BASE_URL` to match new port
- Restart: `docker-compose down && docker-compose up -d`

---

## Security Best Practices

1. **Always change defaults:**
   - Never use `changeme` as password
   - Generate a unique `SECRET_KEY`

2. **Use strong passwords:**
   - Minimum 12 characters
   - Mix uppercase, lowercase, numbers, symbols

3. **Restrict network access:**
   - Use firewall rules to limit access
   - Consider VPN for remote access

4. **Keep updated:**
   - Regularly update Docker images
   - Check for yt-dlp updates

5. **Use HTTPS in production:**
   - Set up reverse proxy with SSL
   - Use Let's Encrypt for free certificates

---

For more information, see the main [README.md](README.md)
