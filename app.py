from flask import Flask, render_template, request, jsonify
from models import init_db, Contact

app = Flask(
    __name__,
    template_folder='templates',
    static_folder='frontend',
    static_url_path='/frontend'
)

# Initialize SQLite database schema
init_db()

@app.route('/')
def home():
    return render_template('home.html', active_page='home')

@app.route('/about')
def about():
    return render_template('about.html', active_page='about')

@app.route('/projects')
def projects():
    return render_template('projects.html', active_page='projects')

@app.route('/skills')
def skills():
    return render_template('skills.html', active_page='skills')

@app.route('/certification')
def certification():
    return render_template('certification.html', active_page='certification')

@app.route('/achievements')
def achievements():
    return render_template('achievements.html', active_page='achievements')

@app.route('/contact')
def contact():
    return render_template('contact.html', active_page='contact')

@app.route('/api/contact', methods=['POST'])
def api_contact():
    """Rest API endpoint for contact form submissions."""
    data = request.get_json()
    if not data:
        return jsonify({'error': 'No data provided.'}), 400
    
    name = data.get('name', '').strip()
    email = data.get('email', '').strip()
    subject = data.get('subject', '').strip()
    message = data.get('message', '').strip()
    
    # Input validation
    if not name or not email or not subject or not message:
        return jsonify({'error': 'All fields are required.'}), 400
        
    if '@' not in email:
        return jsonify({'error': 'Please enter a valid email address.'}), 400
        
    try:
        new_contact = Contact(name=name, email=email, subject=subject, message=message)
        new_contact.save()
        return jsonify({'success': 'Thank you! Your message has been received.'}), 201
    except Exception as e:
        return jsonify({'error': f'Database error: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
