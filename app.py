import os
import re
import json
from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify, send_from_directory
from config import Config
from database import db, Video, AdminUser
import yt_dlp

app = Flask(__name__)
app.config.from_object(Config)

# Initialize database
db.init_app(app)

# Create necessary directories
os.makedirs('data', exist_ok=True)
os.makedirs('static/videos', exist_ok=True)
os.makedirs('static/thumbnails', exist_ok=True)

def extract_youtube_id(url):
    """Extract YouTube video ID from URL"""
    patterns = [
        r'(?:v=|\/)([0-9A-Za-z_-]{11}).*',
        r'(?:embed\/)([0-9A-Za-z_-]{11})',
        r'^([0-9A-Za-z_-]{11})$'
    ]
    
    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)
    return None

def download_video(youtube_id):
    """Download video using yt-dlp with improved settings"""
    url = f'https://www.youtube.com/watch?v={youtube_id}'
    
    ydl_opts = {
        'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
        'outtmpl': f'static/videos/{youtube_id}.%(ext)s',
        'quiet': False,
        'no_warnings': False,
        'extract_flat': False,
        'merge_output_format': 'mp4',
        'postprocessors': [{
            'key': 'FFmpegVideoConvertor',
            'preferedformat': 'mp4',
        }],
        'nocheckcertificate': True,
        'ignoreerrors': False,
        'no_color': True,
        'extractor_args': {
            'youtube': {
                'player_client': ['android', 'web'],
                'skip': ['hls', 'dash']
            }
        }
    }
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"Starting download for video ID: {youtube_id}")
            info = ydl.extract_info(url, download=True)
            
            # Get video information
            video_info = {
                'title': info.get('title', 'Unknown Title'),
                'description': info.get('description', ''),
                'thumbnail': info.get('thumbnail', ''),
                'duration': info.get('duration', 0),
                'filename': f"{youtube_id}.mp4"
            }
            
            print(f"Successfully downloaded: {video_info['title']}")
            return video_info
    except Exception as e:
        print(f"Error downloading video {youtube_id}: {str(e)}")
        import traceback
        traceback.print_exc()
        return None

def init_admin_user():
    """Initialize admin user if not exists"""
    with app.app_context():
        admin = AdminUser.query.filter_by(username=app.config['ADMIN_USERNAME']).first()
        if not admin:
            admin = AdminUser(username=app.config['ADMIN_USERNAME'])
            admin.set_password(app.config['ADMIN_PASSWORD'])
            db.session.add(admin)
            db.session.commit()
            print(f"Admin user created: {app.config['ADMIN_USERNAME']}")

# Routes
@app.route('/')
def index():
    """Student-facing page showing all approved videos"""
    search_query = request.args.get('search', '')
    
    if search_query:
        videos = Video.query.filter(
            Video.title.ilike(f'%{search_query}%')
        ).order_by(Video.added_date.desc()).all()
    else:
        videos = Video.query.order_by(Video.added_date.desc()).all()
    
    return render_template('index.html', videos=videos, search_query=search_query)

@app.route('/watch/<int:video_id>')
def watch(video_id):
    """Watch a specific video"""
    video = Video.query.get_or_404(video_id)
    return render_template('watch.html', video=video)

@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    """Admin login page"""
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        admin = AdminUser.query.filter_by(username=username).first()
        
        if admin and admin.check_password(password):
            session['admin_logged_in'] = True
            session['admin_username'] = username
            flash('Successfully logged in!', 'success')
            return redirect(url_for('admin_panel'))
        else:
            flash('Invalid username or password', 'danger')
    
    return render_template('login.html')

@app.route('/admin/logout')
def admin_logout():
    """Admin logout"""
    session.pop('admin_logged_in', None)
    session.pop('admin_username', None)
    flash('Successfully logged out', 'info')
    return redirect(url_for('index'))

@app.route('/admin')
def admin_panel():
    """Admin panel for managing videos"""
    if not session.get('admin_logged_in'):
        return redirect(url_for('admin_login'))
    
    videos = Video.query.order_by(Video.added_date.desc()).all()
    return render_template('admin.html', videos=videos)

@app.route('/admin/add_video', methods=['POST'])
def add_video():
    """Add a new video"""
    if not session.get('admin_logged_in'):
        return jsonify({'error': 'Unauthorized'}), 401
    
    youtube_url = request.form.get('youtube_url')
    
    if not youtube_url:
        flash('Please provide a YouTube URL', 'danger')
        return redirect(url_for('admin_panel'))
    
    # Extract YouTube ID
    youtube_id = extract_youtube_id(youtube_url)
    
    if not youtube_id:
        flash('Invalid YouTube URL', 'danger')
        return redirect(url_for('admin_panel'))
    
    # Check if video already exists
    existing_video = Video.query.filter_by(youtube_id=youtube_id).first()
    if existing_video:
        flash('This video is already in the library', 'warning')
        return redirect(url_for('admin_panel'))
    
    # Download video
    flash('Downloading video... This may take a few minutes.', 'info')
    video_info = download_video(youtube_id)
    
    if not video_info:
        flash('Failed to download video. Please check the URL and try again.', 'danger')
        return redirect(url_for('admin_panel'))
    
    # Save to database
    new_video = Video(
        youtube_id=youtube_id,
        title=video_info['title'],
        description=video_info['description'],
        thumbnail_url=video_info['thumbnail'],
        duration=video_info['duration'],
        filename=video_info['filename']
    )
    
    db.session.add(new_video)
    db.session.commit()
    
    flash(f'Successfully added: {video_info["title"]}', 'success')
    return redirect(url_for('admin_panel'))

@app.route('/admin/delete_video/<int:video_id>', methods=['POST'])
def delete_video(video_id):
    """Delete a video"""
    if not session.get('admin_logged_in'):
        return jsonify({'error': 'Unauthorized'}), 401
    
    video = Video.query.get_or_404(video_id)
    
    # Delete video file
    video_path = os.path.join('static/videos', video.filename)
    if os.path.exists(video_path):
        os.remove(video_path)
    
    # Delete from database
    db.session.delete(video)
    db.session.commit()
    
    flash('Video deleted successfully', 'success')
    return redirect(url_for('admin_panel'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        init_admin_user()
    
    port = app.config['INTERNAL_PORT']
    print(f"Starting {app.config['APP_NAME']} on port {port}")
    print(f"Access at: {app.config['BASE_URL']}")
    app.run(host='0.0.0.0', port=port, debug=True)
