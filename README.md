# 🎓 Student Attendance System  
A simple and clean attendance management system built using **Flask + SQLite**, with a responsive frontend.

---

## 🚀 Features
- Add a single student  
- Add multiple students (batch mode)  
- View all students  
- Check-in / Check-out attendance  
- View attendance logs  
- Clean dashboard UI  
- Works locally or on a server (Cloudflare Tunnel / Nginx / EC2)

---

## 🛠 Tech Stack  
- **Backend:** Python Flask  
- **Database:** SQLite  
- **Frontend:** HTML + CSS + JavaScript  
- **Deployment Optional:** EC2 + Gunicorn + Nginx OR Cloudflare Tunnel

---

## 📁 Project Structure

```
student-attendance/
│── app.py
│── attendance.db
│── requirements.txt
│── static/
│   └── dashboard.js
│── templates/
│   └── index.html
└── README.md
```

---

## 🧩 API Endpoints

| Method | Endpoint        | Description |
|--------|----------------|-------------|
| POST   | `/add-student` | Add a single student |
| POST   | `/add-students` | Add multiple students (CSV or JSON) |
| GET    | `/students` | Fetch all students |
| DELETE | `/student/<id>` | Delete a student |
| POST   | `/checkin` | Student check-in |
| POST   | `/checkout` | Student check-out |
| GET    | `/attendance` | Get all attendance logs |

---

## 💻 Run Locally

### 1️⃣ Create & activate virtual environment
```bash
python -m venv venv
source venv/bin/activate     # Linux / Mac
venv\Scripts\activate        # Windows
```

### 2️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

### 3️⃣ Run the app
```bash
python app.py
```

### 4️⃣ Visit on browser  
```
http://127.0.0.1:5000
```

---

## ☁️ Deploy on Server (EC2)

### 1️⃣ Install requirements
```bash
sudo yum install python3 nginx -y
pip install flask gunicorn
```

### 2️⃣ Start Gunicorn
```bash
gunicorn --bind unix:app.sock -m 007 app:app
```

### 3️⃣ Configure Nginx
```
server {
    listen 80;

    location / {
        proxy_pass http://unix:/home/ec2-user/student-attendance/app.sock;
        include proxy_params;
    }

    location /static/ {
        alias /home/ec2-user/student-attendance/static/;
    }
}
```

### 4️⃣ Restart services
```bash
sudo systemctl restart nginx
```

---

## 🌍 Optional: Cloudflare Tunnel
Run locally:
```bash
cloudflared tunnel --url http://localhost:5000
```
Then Cloudflare gives you a public link.

---

## 🏁 Final Notes
- The system is lightweight and easy to deploy.  
- Works on Windows, Linux, EC2, Cloudflare.  
- Fully open-source — customize however you like.

---

## 👨‍💻 Author
**Ahmed Hamed**  
Cloud & DevOps Engineer  
GitHub: https://github.com/ahmed1707hamed-tech
