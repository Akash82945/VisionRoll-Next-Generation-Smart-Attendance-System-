<!-- VisionRoll | Computer Vision and Full-Stack Engineering -->
<div align="center">

<img src="docs/assets/visionroll-banner.svg" width="100%" alt="VisionRoll smart attendance system: MTCNN face detection, FaceNet embeddings, cosine matching and teacher review."/>

### A face-recognition attendance prototype with separate staff and student portals

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)
![FaceNet](https://img.shields.io/badge/FaceNet-805AD5?style=for-the-badge)
![MTCNN](https://img.shields.io/badge/MTCNN-55408B?style=for-the-badge)

[Overview](#project-overview) · [Features](#application-modules) · [Architecture](#system-architecture) · [Quick Start](#quick-start) · [API](#api-reference) · [Privacy](#privacy-and-limitations)

</div>

---

## Project Overview

**VisionRoll — Next Generation Smart Attendance System** is an academic computer vision project developed for the attendance-management workflow at Khalsa College of Engineering and Technology (KCET).

It combines a FastAPI web application with MTCNN face detection, pretrained FaceNet embeddings and cosine-similarity matching. Students collect their own face samples and request attendance during a teacher-created session; staff review the pending record before confirmation.

The system is designed as a local educational prototype, not a verified production biometric identity system.

<div align="center">
  <img src="docs/assets/visionroll-overview.svg" width="100%" alt="VisionRoll system overview: student webcam request, MTCNN and FaceNet recognition engine, pending staff review and local attendance storage."/>
</div>

*Project overview illustration — conceptual student portal, recognition engine and staff portal, with no real student data.*

## Application Modules

<table>
<tr>
<td width="50%" valign="top">

### Staff Portal

- Teacher and administrator login
- Student registration and records
- Face-sample collection progress
- Embedding gallery generation
- Subject-based attendance sessions
- Pending attendance review and manual status assignment
- Weekly/monthly analytics and CSV report export

</td>
<td width="50%" valign="top">

### Student Portal

- Student login and profile
- Webcam-based face sample collection
- Fast capture option
- Attendance request during an active session
- Current attendance status
- Personal attendance summary

</td>
</tr>
<tr>
<td width="50%" valign="top">

### Computer Vision Engine

- MTCNN face detection and alignment
- FaceNet feature embeddings
- Cosine-similarity comparison with gallery
- Configurable recognition threshold
- Optional liveness and anti-spoof heuristics

</td>
<td width="50%" valign="top">

### Attendance & Data Layer

- Subject-based attendance logging
- Pending and confirmed state workflow
- Duplicate-attendance checks
- Local CSV and JSON persistence
- Legacy SQLite embedding mirror
- Local backup utility

</td>
</tr>
</table>

## System Architecture

<div align="center">
  <img src="docs/assets/visionroll-workflow.svg" width="100%" alt="VisionRoll workflow showing student enrollment, embedding gallery generation, attendance request, face matching, rejection or pending status, teacher confirmation and CSV attendance log."/>
</div>

*End-to-end workflow — enrollment builds the gallery; a daily attendance request matches against that gallery and requires staff review.*

<details>
<summary><b>View technical architecture diagram</b></summary>

```mermaid
flowchart LR
    A[Staff enrollment] --> B[Consenting student captures samples]
    B --> C[MTCNN detect and align]
    C --> D[FaceNet embedding gallery]
    E[Active attendance session] --> F[Student webcam request]
    F --> G[MTCNN + FaceNet]
    D --> H[Cosine similarity matching]
    G --> H
    H --> I{Accepted match?}
    I -->|No| J[Retry or manual review]
    I -->|Yes| K[Pending attendance record]
    K --> L[Staff confirmation]
    L --> M[Attendance log and reporting]
    classDef process fill:#28213f,stroke:#a58ade,color:#f5efff
    classDef storage fill:#47305e,stroke:#c5a4ff,color:#fff
    classDef pending fill:#503b25,stroke:#f3bf7a,color:#fff
    class A,B,C,E,F,G,H,I,J,L process
    class D,M storage
    class K pending
```

</details>

### Recognition Pipeline

| Stage | Implementation |
| :--- | :--- |
| Face acquisition | Webcam image capture through the web portal |
| Detection and alignment | MTCNN |
| Feature encoding | Pretrained FaceNet model using PyTorch |
| Enrollment | Per-student feature gallery |
| Matching | Cosine similarity against saved embeddings and expected student ID |
| Attendance | Pending record and staff confirmation |
| Reporting | Attendance summaries, analytics and CSV export |

> Generating the gallery uses the pretrained encoder; it does not train a new FaceNet neural network from scratch.

## Technology Stack

| Layer | Tools |
| :--- | :--- |
| Frontend | HTML, CSS, JavaScript, Jinja2 templates |
| Backend | Python, FastAPI, Uvicorn, Starlette sessions |
| Computer vision | MTCNN, OpenCV, Pillow |
| Deep learning | FaceNet, facenet-pytorch, PyTorch, TorchVision |
| Data handling | Pandas, NumPy |
| Storage | Local JSON galleries, CSV attendance logs, SQLite legacy mirror |

## Quick Start

### Requirements

- Python 3 with a version compatible with the installed PyTorch and imaging dependencies
- Windows for the included batch launchers
- Webcam with browser permission
- Internet access for first-time dependency installation and any required model weights

**Start in local-only mode for development and demonstration.**

### 1. Clone the repository

```bash
git clone https://github.com/Akash82945/VisionRoll-Next-Generation-Smart-Attendance-System-.git
cd VisionRoll-Next-Generation-Smart-Attendance-System-
```

### 2. Set up the environment

On Windows, run `setup.bat`, or install manually in PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 3. Create a local staff account

Run on the server machine and choose a strong password when prompted.

```bash
python scripts/set_password.py local_admin --role admin
```

The runtime user file is intentionally ignored by Git; real credentials are not distributed with the repository.

### 4. Launch the application

Run `run_web.bat` and choose option **1 (local laptop)**, or start Uvicorn directly:

```bash
python -m uvicorn src.ui.app:app --host 127.0.0.1 --port 8000
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000).

<details>
<summary><b>Local development network modes</b></summary>

The Windows launcher also supports HTTP and HTTPS on a trusted development Wi-Fi network. Enable a network mode only in an authorized test environment, and use properly trusted HTTPS for webcam access on another device. Do not expose the development server to the public internet or bypass certificate validation. For normal demonstration, localhost is the preferred option.

</details>

## Attendance Workflow

1. Staff register an authorized student account.
2. A consenting student collects face samples through the student portal.
3. Staff generate the embedding gallery using **Sync Database / Train Model**.
4. The teacher opens a subject-based attendance session.
5. The student submits a webcam attendance request.
6. The recognition engine compares the captured face with the enrolled account.
7. A successful match creates a pending attendance record.
8. Staff confirm the record and consult the attendance reports.

## API Reference

Selected application routes implemented in FastAPI.

| Method | Endpoint | Purpose |
| :--- | :--- | :--- |
| POST | `/api/students/register` | Register student |
| POST | `/api/dataset/capture-sample` | Collect student face sample |
| POST | `/api/model/train` | Generate the embedding gallery |
| POST | `/api/attendance/session/start` | Open a subject attendance session |
| POST | `/api/attendance/mark` | Submit student attendance |
| POST | `/api/attendance/confirm` | Confirm pending attendance |
| GET | `/api/attendance/student-summary` | Student attendance summary |
| GET | `/admin/reports/attendance.csv` | Export attendance report |
| POST | `/api/register-face` | Staff face sample endpoint |
| POST | `/api/generate-embedding` | Staff gallery generation endpoint |
| POST | `/api/recognize-face` | Staff face recognition endpoint |
| POST | `/api/mark-attendance` | Staff pending attendance endpoint |

API documentation is available through FastAPI at [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) when the local app is running.

## Repository Structure

```text
VisionRoll/
├── config.py                      Recognition and runtime configuration
├── main.py                        Optional CLI
├── requirements.txt
├── setup.bat                      Windows environment setup
├── run_web.bat                    Web launcher
├── docs/
│   ├── assets/                    Portfolio banner
│   ├── PROJECT_STRUCTURE.md        Complete structure map
│   └── screenshots/               Screenshot instructions
├── web/
│   ├── app.py                     FastAPI application and routes
│   ├── templates/                 Staff and student pages
│   └── static/                    Styling and browser logic
├── src/
│   ├── api/                       Face recognition endpoints
│   ├── services/                  Detection, embeddings, auth and attendance
│   └── ui/app.py                   ASGI entry point
├── scripts/                       Setup, launcher and local account tools
└── data/                          Local runtime data (ignored by Git)
```

See the [complete project structure](docs/PROJECT_STRUCTURE.md) for further details.

## Privacy and Limitations

- Obtain informed consent and the appropriate institutional authorization before collecting biometric samples. For education settings, use synthetic or approved test data wherever possible and provide a non-biometric attendance alternative.
- Keep face images, embeddings, credentials, certificates and attendance records out of Git. The repository's [ignore rules](.gitignore) exclude these local runtime files.
- Recognition can produce false matches or rejections. Lighting, camera quality, sample diversity and threshold settings affect results; staff review is important.
- Optional liveness and anti-spoof checks are experimental heuristics and are disabled by default in the current configuration. They are not a validated defense against spoofing.
- No independent accuracy, security or load-testing results are provided. Before real deployment, the prototype requires privacy review, stronger password storage, access-control review, secure hosting and recognition evaluation.

## Screenshots and Demonstration

The repository contains the web templates and a [screenshot checklist](docs/screenshots/README.txt), but does not currently contain actual interface screenshots. The banner, system overview and workflow illustrations above are conceptual project visuals, not screenshots.

For portfolio screenshots, capture the running application with synthetic accounts, and remove personal records, face images and other identifying details.

## Troubleshooting

| Symptom | Suggested check |
| :--- | :--- |
| Camera not available | Allow camera permission, close other camera applications and run locally. |
| Face not recognized | Confirm the correct account, sufficient consented samples and a generated embedding gallery; use good lighting. |
| Attendance unavailable | Staff must create an active subject session before the request. |
| Login unsuccessful | Verify the account role and reset credentials with the server-side password tool if authorized. |
| Dependency error | Confirm the virtual environment is active and install the project's requirements. |

For optional CLI operation, run `python main.py`.

---

<div align="center">

**VisionRoll · Computer Vision & Full-Stack Academic Project**

[Repository](https://github.com/Akash82945/VisionRoll-Next-Generation-Smart-Attendance-System-) · [GitHub Portfolio](https://github.com/Akash82945)

</div>
