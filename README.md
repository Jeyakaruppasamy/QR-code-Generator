🧾 QR Code Generator (Frontend + Backend Integration)

A simple and elegant QR Code Generator Web Application built using HTML, CSS, and JavaScript, with support for backend API integration to generate and verify QR codes securely.

🚀 Features

📱 Generate QR codes dynamically using backend API

✅ Verify generated QR codes with a 6-digit verification code

💾 Download generated QR codes as PNG images

🧠 Backend-ready (FastAPI, Node.js, Flask, etc.)

💡 Interactive status messages (Success, Error, Info)

🎨 Clean, responsive UI with animations and alerts

🏗️ Project Structure
QR-Code-Generator/
│
├── index.html         # Main application file
├── README.md          # Documentation file
└── (optional backend) # Backend folder (FastAPI / Flask / Node.js)

⚙️ Prerequisites

Before running this project, make sure you have:

A modern web browser (Chrome, Edge, Firefox)

A backend server with the following endpoints:

/api/generate-qr → for generating the QR code

/api/verify-code → for verifying the code

🧩 Backend Configuration

In the JavaScript code (inside index.html), update the following section to match your backend API URLs:

const BACKEND_CONFIG = {
    baseURL: 'http://localhost:3000', // Your backend base URL
    endpoints: {
        generateQR: '/api/generate-qr',
        verifyCode: '/api/verify-code'
    }
};


If your backend runs on FastAPI or Flask, make sure CORS is enabled for frontend access.

Example FastAPI Backend Snippet
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import qrcode
import base64
from io import BytesIO

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/api/generate-qr")
async def generate_qr(data: dict):
    qr_data = f"{data['fullName']} | {data['mobileNumber']} | {data['email']} | {data['itemName']} | {data['quantity']}"
    qr = qrcode.make(qr_data)
    buffer = BytesIO()
    qr.save(buffer, format="PNG")
    img_str = base64.b64encode(buffer.getvalue()).decode()
    return {"success": True, "image": img_str, "verificationCode": "123456"}

@app.post("/api/verify-code")
async def verify_code(data: dict):
    if data["code"] == "123456":
        return {"success": True}
    return {"success": False, "message": "Invalid code"}

🖥️ How to Run
Option 1: Run Frontend Only

Open index.html in any browser.

Update backend URL (if applicable).

Generate and verify QR codes directly through your backend.

Option 2: Host on a Local Server

To enable API fetch and avoid CORS/local file restrictions:

# For Python
python -m http.server 8000


Then open http://localhost:8000
.

💡 How It Works

The user enters name, mobile number, email, item name, and quantity.

The frontend sends this data as JSON to your backend endpoint /api/generate-qr.

The backend generates a QR image and sends it back as a base64 string or image URL.

The frontend displays the QR code and verification code.

The user can enter the verification code in the “Verify QR Code” section to confirm validity.

🎨 UI Preview
Action	Description
🧾 Form	Enter user and item details
🌀 Status Message	Shows request info and errors
🖼️ QR Display	Displays generated QR code
💾 Download	Download QR code as PNG
🔐 Verify	Validate QR using 6-digit code
🧰 Technologies Used

Frontend: HTML5, CSS3, JavaScript (Vanilla)

Backend (Recommended): FastAPI or Flask

Libraries: QRCode, Fetch API

Extras: Responsive design, Custom alerts, Animations

📜 License

This project is open-source and available under the MIT License.
Feel free to modify and use it for personal or commercial projects.

👨‍💻 Author

Jeya Janilakshmanan
💼 GitHub: https://github.com/Jeyakaruppasamy

📧 Email: jeyabioinfo@gmail.com