
import uvicorn
import os

if __name__ == "__main__":
    print("[+] Launching Multi-Label Chest Disease Detection System...")
    print("[+] Web Interface URL: http://127.0.0.1:8000")
    uvicorn.run("server:app", host="127.0.0.1", port=8000, reload=True)
