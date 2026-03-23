# MyTube - Educational Video Proxy

A Docker-containerized web application that allows you to host and manage a curated library of YouTube videos for educational purposes. Perfect for parents who want to provide their children with safe, approved educational content without giving them access to YouTube.com.

## Features

✅ **Admin Panel** - Secure web interface to add and manage approved videos  
✅ **Video Download** - Automatically downloads and hosts videos locally  
✅ **Student Interface** - Clean, kid-friendly interface to browse and watch videos  
✅ **Search Functionality** - Easy search to find specific educational content  
✅ **Docker Containerized** - Simple deployment with Docker Compose  
✅ **No YouTube Access Required** - Videos are served directly from your server  
✅ **Secure Authentication** - Password-protected admin panel  
✅ **Configurable** - Customize app name, URLs, and ports via environment variables  

## Prerequisites

- Docker and Docker Compose installed
- Sufficient disk space for video storage
- Internet connection for downloading videos

## Quick Start

### 1. Download/Clone the code and Navigate to MyTube Directory

```bash
cd /MyTube
```

### 2. Configure Environment

Copy the example environment file and update with your settings:

```bash
cp .env.example .env
```

Edit `.env` file with your preferred settings:

```env
# Application Name (appears in browser and UI)
APP_NAME=MyTube

# Base URL (how users will access the application)
BASE_URL=http://localhost:8080

# External port (port on host machine)
EXTERNAL_PORT=8080

# Internal port (port inside container - usually leave as 5000)
INTERNAL_PORT=5000

# Flask secret key (generate a secure random string)
SECRET_KEY=your-random-secret-key

# Admin credentials
ADMIN_USERNAME=admin
ADMIN_PASSWORD=YourSecurePassword
```

**Important:** Change the default password before deployment!

### 3. Build and Start

Using the setup script (recommended):
```bash
./setup.sh
```

Or manually:
```bash
# Build and start the container
docker-compose up -d

# View logs (optional)
docker-compose logs -f
```

### 4. Access the Application

Based on your configuration:
- **Student Interface**: `{BASE_URL}` (default: http://localhost:8080)
- **Admin Panel**: `{BASE_URL}/admin/login` (default: http://localhost:8080/admin/login)

Default credentials (if not changed in .env):
- Username: `admin`
- Password: `changeme`

## Configuration Options

MyTube can be fully configured via the `.env` file:

### Application Settings

- **APP_NAME**: The name displayed in the browser and UI (default: "MyTube")
- **BASE_URL**: The full URL users will use to access the app
  - Local examples: `http://localhost:8080`, `http://192.168.1.100:9000`
  - Domain examples: `https://mytube.example.com`, `http://videos.local`

### Port Configuration

- **EXTERNAL_PORT**: Port on your host machine (what you type in browser)
- **INTERNAL_PORT**: Port inside the Docker container (usually 5000, rarely needs changing)

**Examples:**
- Access on port 8080: `EXTERNAL_PORT=8080`
- Access on port 3000: `EXTERNAL_PORT=3000`
- Access on port 80 (HTTP): `EXTERNAL_PORT=80`
- Access on port 443 (HTTPS with reverse proxy): `EXTERNAL_PORT=443`

### Security Settings

- **SECRET_KEY**: Flask session encryption key (generate a long random string)
- **ADMIN_USERNAME**: Admin login username
- **ADMIN_PASSWORD**: Admin login password (use a strong password!)

## Usage

### Adding Videos (Admin)

1. Log in to the admin panel at `/admin/login`
2. Enter a YouTube URL or video ID in the "Add New Video" form
3. Click "Download & Add" - the video will be downloaded (this may take a few minutes)
4. The video will appear in your library once downloaded

**Supported URL formats:**
- Full URL: `https://www.youtube.com/watch?v=dQw4w9WgXcQ`
- Short URL: `https://youtu.be/dQw4w9WgXcQ`
- Video ID only: `dQw4w9WgXcQ`

### Watching Videos (Students)

1. Visit the homepage at your configured BASE_URL
2. Browse available videos or use the search bar
3. Click "Watch" on any video to view it
4. Videos play directly without any YouTube branding or recommendations

### Managing Videos (Admin)

- **View All Videos**: Admin panel shows all videos with thumbnails and metadata
- **Delete Videos**: Click the "Delete" button next to any video to remove it
- **Monitor Library**: See total video count in the admin panel

## Advanced Configuration Examples

### Example 1: Different Port

To run on port 3000:

```env
BASE_URL=http://localhost:3000
EXTERNAL_PORT=3000
INTERNAL_PORT=5000
```

### Example 2: Access from Local Network

To access from other devices on your network:

1. Find your server's IP: `ip addr` or `hostname -I`
2. Configure `.env`:

```env
BASE_URL=http://192.168.1.100:8080
EXTERNAL_PORT=8080
INTERNAL_PORT=5000
```

3. Ensure your firewall allows the port
4. Access from any device: `http://192.168.1.100:8080`

### Example 3: Custom Application Name

Brand it as your own:

```env
APP_NAME=Family Learning Videos
BASE_URL=http://localhost:8080
```

### Example 4: Behind Reverse Proxy (with domain)

If using nginx/Traefik with SSL:

```env
APP_NAME=MyTube
BASE_URL=https://videos.example.com
EXTERNAL_PORT=443
INTERNAL_PORT=5000
```

## Docker Commands

```bash
# Start the application
docker-compose up -d

# Stop the application
docker-compose down

# View logs
docker-compose logs -f

# Restart after .env changes
docker-compose down
docker-compose up -d

# Rebuild after code changes
docker-compose up -d --build

# Check status
docker-compose ps
```

## Storage Management

Videos and database are stored in these directories:
- `./data/` - SQLite database
- `./static/videos/` - Downloaded video files
- `./static/thumbnails/` - Video thumbnails

Videos can consume significant disk space. To manage:

1. **Check disk usage**: `du -sh static/videos/`
2. **Delete unused videos**: Use the admin panel
3. **Backup videos**: `cp -r static/videos/ /backup/location/`

## Security Considerations

⚠️ **Important Security Notes:**

1. **Change Default Password**: Always change admin password in production
2. **Use Strong Secret Key**: Generate a random 64+ character string
3. **Network Access**: Restrict to trusted networks via firewall if possible
4. **HTTPS**: Use a reverse proxy with SSL for public/external access
5. **Regular Updates**: Keep Docker images and dependencies updated

## Troubleshooting

### Video Download Fails

**Solutions**:
- Check internet connection
- Verify YouTube URL is correct and video is public
- Update yt-dlp: Edit `requirements.txt` and rebuild

### Port Already in Use

**Solutions**:
- Change `EXTERNAL_PORT` in `.env` to another port
- Or stop the service using that port: `sudo lsof -i :8080`

### Can't Access from Other Devices

**Solutions**:
- Update `BASE_URL` to use your server's IP address
- Check firewall: `sudo ufw allow 8080` (or your port)
- Verify Docker is listening: `docker-compose ps`

### Container Won't Start

**Solutions**:
```bash
# Check logs for errors
docker-compose logs

# Remove and recreate
docker-compose down
docker-compose up -d --build
```

### Permission Errors

**Solutions**:
```bash
# Fix permissions on mounted volumes
sudo chown -R 1000:1000 data/ static/
```

## Copyright Notice

⚠️ **Important**: This application is intended for **personal, educational use only**. 

- Only download videos you have permission to download
- Respect copyright laws in your jurisdiction
- Designed for hosting educational content for your own family
- Do not redistribute downloaded content

## Technical Details

### Stack
- **Backend**: Python 3.11, Flask 3.0
- **Database**: SQLite
- **Video Processing**: yt-dlp, ffmpeg
- **Frontend**: Bootstrap 5, Bootstrap Icons
- **Container**: Docker

### Architecture
- Downloads videos using yt-dlp library
- Stores video files locally in filesystem
- Serves videos via Flask static file serving
- SQLite database for video metadata
- Session-based admin authentication
- Fully configurable via environment variables

## Project Structure

```
MyTube/
├── app.py                    # Main Flask application
├── config.py                 # Configuration management
├── database.py               # Database models
├── requirements.txt          # Python dependencies
├── Dockerfile               # Docker image definition
├── docker-compose.yml       # Docker Compose configuration
├── .env.example             # Example environment config
├── setup.sh                 # Automated setup script
├── templates/               # HTML templates
│   ├── base.html
│   ├── index.html           # Student interface
│   ├── watch.html           # Video player
│   ├── login.html           # Admin login
│   └── admin.html           # Admin panel
├── data/                    # Database (auto-created)
└── static/                  # Static files (auto-created)
    └── videos/              # Downloaded videos
```

## Support

For issues or questions:
- Check the troubleshooting section above
- Review Docker logs: `docker-compose logs -f`
- Verify all prerequisites are installed
- Check `.env` configuration

## License

This project is provided as-is for personal educational use.

---

**Built with ❤️ for safe, controlled educational content access**
