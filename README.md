# Diagno — AI-Powered Multi-Disease Diagnostic Platform

> Early detection saves lives. Diagno puts clinical-grade AI directly in your hands.

Diagno is an AI-powered diagnostic platform designed to predict and analyze four major health conditions: **Heart Disease**, **Diabetes**, **Lung Cancer**, and **Breast Cancer**. By combining advanced machine learning models with a modern, intuitive interface, Diagno enables users to perform quick health assessments, extract clinical parameters from medical reports, and export results as professional PDF files.

---

## 🛠️ Complete Tech Stack

### 💻 Frontend
* **Core Framework**: React 18 + Vite (for high-performance local bundling and fast page reloads)
* **Routing**: React Router v6 (declarative client-side routing)
* **Styling**: Custom CSS (Vanilla CSS design system emphasizing neon accents, dark mode glassmorphism) & Styled Components
* **PDF Utility**: `pdf-lib` (for client-side PDF document generation and styling of diagnostic reports)
* **Iconography & Notifications**: `react-icons` (icons suite) and `react-toastify` (toast feedback)
* **Mapping/Locations**: Leaflet & `react-leaflet` (for mapping features/clinics locator)

### ⚙️ Backend
* **Runtime Environment**: Node.js
* **Framework**: Express.js (REST API server)
* **Database**: MongoDB + Mongoose (NoSQL database modeling schemas for users, logs, and diagnostics)
* **Authentication**: JSON Web Tokens (JWT) for secure user sessions (Access and Refresh token flow) and `bcrypt` for password hashing
* **File Uploads**: Multer (to process uploaded lab reports and medical imaging scans)

### 🤖 Machine Learning & Data Scraping
* **Core Language**: Python 3.9+
* **ML Algorithms**:
  * **Heart Disease**: Logistic Regression (trained on the UCI Cleveland dataset)
  * **Diabetes**: Logistic Regression (trained on the Pima Indians dataset)
  * **Breast Cancer**: Support Vector Machine (SVM) (trained on Wisconsin Diagnostic dataset)
  * **Lung Cancer**: Convolutional Neural Network (CNN) (trained on CT scan images)
* **Data Scrapers**: PyMuPDF (`fitz`) (for parsing parameters from uploaded clinical reports)
* **Image Processing**: Pillow (`PIL`) (for formatting CT scans prior to running CNN models)

---

## ⚙️ Environment Variables Setup

Configure the `.env` files in both components.

### 1. Backend Environment Variables (`Backend/.env`)
Create a file named `.env` in the `Backend/` directory and populate it with:

| Key | Example Value | Description |
| :--- | :--- | :--- |
| `PORT` | `8080` | Port number the backend server runs on |
| `MONGODB_URI` | `mongodb://127.0.0.1:27017/diagno` | Local MongoDB or remote Atlas connection string |
| `CORS_ORIGIN` | `http://localhost:5173` | The URL of the React frontend |
| `ACCESS_TOKEN_SECRET` | `your_access_token_secret` | High entropy secret string for JWT access tokens |
| `ACCESS_TOKEN_EXPIRY` | `1d` | Token expiry duration |
| `REFRESH_TOKEN_SECRET` | `your_refresh_token_secret` | Secret string for JWT refresh tokens |
| `REFRESH_TOKEN_EXPIRY` | `10d` | Refresh token expiry duration |
| `PYTHON_COMMAND` | `python` (or `python3` / virtualenv python path) | System command or path to run Python scripts |

### 2. Frontend Environment Variables (`Frontend/.env`)
Create a file named `.env` in the `Frontend/` directory:

| Key | Value | Description |
| :--- | :--- | :--- |
| `VITE_API_URL` | `http://localhost:8080` | The backend API base URL |

---

## 🚀 How to Install and Run the Project

Follow these instructions step-by-step to set up and run the project locally.

### Prerequisites
* **Node.js** (v18 or higher)
* **npm** (v9 or higher)
* **MongoDB** (Ensure a local instance is running, or get an Atlas Connection URI)
* **Python** (v3.9 or higher, with `pip` package manager installed)

---

### Step 1: Clone the Repository
```bash
git clone https://github.com/GVBharadwaj18/Diagno.git
cd Diagno
```

### Step 2: Set Up Python Virtual Environment (ML Layer Dependencies)
Since Diagno relies on Python packages for running Machine Learning predictions and parsing PDFs, we set up a Python virtual environment inside the `Backend/` directory.

1. **Navigate to the Backend directory:**
   ```bash
   cd Backend
   ```
2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   ```
3. **Activate the virtual environment:**
   * **Windows (Command Prompt):**
     ```cmd
     .\venv\Scripts\activate
     ```
   * **Windows (PowerShell):**
     ```powershell
     .\venv\Scripts\Activate.ps1
     ```
   * **macOS/Linux:**
     ```bash
     source venv/bin/activate
     ```
4. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
5. **Configure `PYTHON_COMMAND` in `Backend/.env`:**
   * If you are running the app with the activated virtual environment, you can set `PYTHON_COMMAND=python`.
   * Alternatively, you can use the direct path to the virtualenv python interpreter inside `.env`, such as:
     * Windows: `PYTHON_COMMAND=./venv/Scripts/python`
     * macOS/Linux: `PYTHON_COMMAND=./venv/bin/python`

---

### Step 3: Install Node.js Dependencies

1. **For the Backend API Server:**
   Ensure you are in the `Backend` directory:
   ```bash
   npm install
   ```
2. **For the Frontend Client:**
   Navigate to the `Frontend` directory and install dependencies:
   ```bash
   cd ../Frontend
   npm install
   ```

---

### Step 4: Run the Application

You can choose to run both backend and frontend servers together using a concurrent script, or boot them up individually.

#### Method A: Concurrent Execution (Recommended)
Start both servers simultaneously using a single command:
1. Navigate to the `Backend` directory:
   ```bash
   cd Backend
   ```
2. Run the concurrent dev script:
   ```bash
   npm run dev
   ```
   *This commands boots up both the Express server (port `8080`) and the React development server (port `5173`).*

#### Method B: Separate Execution
If you prefer running them in separate terminals:
* **Terminal 1 (Backend):**
  ```bash
  cd Backend
  npm run server
  ```
* **Terminal 2 (Frontend):**
  ```bash
  cd Frontend
  npm run dev
  ```

---

## 👥 Project Contributors

We appreciate the efforts of everyone who contributed to this project:

- [**GV Bharadwaj** (GVBharadwaj18)](https://github.com/GVBharadwaj18/)
- [**Pradeep** (pradeep2702999)](https://github.com/pradeep2702999)
- [**Raghavendra Sai** (raghavendrasai27)](https://github.com/raghavendrasai27)
- [**Deepak** (Deepak1081)](https://github.com/Deepak1081)
- [**Teja Sai** (tejasaich47-rgb)](https://github.com/tejasaich47-rgb)


