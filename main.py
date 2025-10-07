from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import qrcode
import base64
from io import BytesIO
import random

app = FastAPI()

# Allow frontend access (CORS)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all origins for dev
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Database simulation (in memory)
verification_codes = {}

# Request models
class QRRequest(BaseModel):
    fullName: str
    mobileNumber: str
    email: str
    itemName: str
    quantity: str

class VerifyRequest(BaseModel):
    code: str


@app.post("/api/generate-qr")
def generate_qr(data: QRRequest):
    """Generate QR code and return base64 image with verification code"""
    # Create verification code
    verification_code = str(random.randint(100000, 999999))
    verification_codes[verification_code] = data.fullName  # store for later verification

    # Create QR content
    qr_content = f"""
    Name: {data.fullName}
    Mobile: {data.mobileNumber}
    Email: {data.email}
    Item: {data.itemName}
    Quantity: {data.quantity}
    Verification Code: {verification_code}
    """

    # Generate QR
    qr = qrcode.QRCode(version=1, box_size=10, border=4)
    qr.add_data(qr_content.strip())
    qr.make(fit=True)
    img = qr.make_image(fill="black", back_color="white")

    # Convert to base64
    buffer = BytesIO()
    img.save(buffer, format="PNG")
    img_str = base64.b64encode(buffer.getvalue()).decode("utf-8")

    return {
        "success": True,
        "image": img_str,
        "verificationCode": verification_code
    }


@app.post("/api/verify-code")
def verify_code(data: VerifyRequest):
    """Verify the 6-digit code"""
    if data.code in verification_codes:
        name = verification_codes[data.code]
        return {"success": True, "message": f"Code belongs to {name}"}
    else:
        raise HTTPException(status_code=400, detail="Invalid or expired code")


@app.get("/")
def root():
    return {"message": "QR Code Generator API is running!"}
