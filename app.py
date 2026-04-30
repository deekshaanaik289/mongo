from flask import Flask, request, render_template, redirect
from pymongo import MongoClient
from bson import ObjectId

app = Flask(__name__)

# MongoDB connection
client = MongoClient("mongodb://localhost:27017/")
db = client["college_db"]
collection = db["complaints"]

# Home page
@app.route('/')
def home():
    return render_template("index.html")


# Add complaint (FIXED)
@app.route('/add', methods=['POST'])
def add_complaint():
    print("FORM SUBMITTED")

    data = {
        "student_name": request.form.get("student_name"),
        "student_id": request.form.get("student_id"),
        "type": request.form.get("type"),
        "location": request.form.get("location"),
        "priority": request.form.get("priority"),
        "description": request.form.get("description"),
        "status": "pending"
    }

    collection.insert_one(data)

    return redirect('/admin')   # ✅ redirect works


# Admin page
@app.route('/admin', methods=['GET'])   # ✅ explicitly allow GET
def admin():
    complaints = list(collection.find())
    return render_template("admin_page.html", complaints=complaints)


# Update complaint status
@app.route('/update/<id>', methods=['GET'])
def update_status(id):
    collection.update_one(
        {"_id": ObjectId(id)},
        {"$set": {"status": "resolved"}}
    )
    return redirect('/admin')

@app.route('/delete/<id>')
def delete_complaint(id):
    collection.delete_one({"_id": ObjectId(id)})
    return redirect('/admin')


# Run app
if __name__ == "__main__":
    app.run(debug=True)   # ✅ turn ON debug