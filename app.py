from flask import Flask, render_template, send_file
from pymongo import MongoClient
import os

app = Flask(__name__)

# MongoDB Atlas connection string
MONGO_URI = "mongodb+srv://veeravarsha2k:veeravarsha2k@cluster0.o35qy.mongodb.net/"
#mongodb+srv://veeravarsha2k:veeravarsha2k@cluster0.o35qy.mongodb.net/
client = MongoClient(MONGO_URI)

# Select database and collection
db = client['myFirstDatabase']
resumes_collection = db['resumes']

@app.route('/')
def index():
    # Fetch the first resume document
    resume = resumes_collection.find_one()

    # Pass all the data to the template
    return render_template(
        'index.html',
        about=resume.get('about', {}),
        projects=resume.get('projects', []),
        skills=resume.get('skills', []),
        education=resume.get('education', []),
        experience=resume.get('experience', []),
        certifications=resume.get('certifications', []),
        languages=resume.get('languages', []),
        interests=resume.get('interests', []),
        
    )

@app.route('/download_resume')
def download_resume():
    resume_path = os.path.join('static', 'resume', 'Varshaa_Resume.pdf')  # Replace with your file path
    return send_file(resume_path, as_attachment=True)
if __name__ == '__main__':
    app.run()
