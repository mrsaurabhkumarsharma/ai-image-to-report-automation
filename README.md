# AI Image-to-Report Automation

A Python tool that reads captured images with **vision AI** and turns them into structured reports, with no manual typing. When a report is ready, it sends an email alert automatically.

> The source code is not public. This repository documents how the tool works. A live walkthrough is available on request.

## The problem

Information arrived as photos and scans that someone had to read and type into a sheet by hand. It was slow and error-prone.

## Features

- **Vision AI APIs (OpenAI and Gemini)** read each image and pull out the data fields
- Results are saved as **Excel or SQL** reports, one row per image
- **Email alerts** go out automatically when a report is ready
- Works on a folder of images in one run

## How it works

```
Folder of images
      |
      v
Vision AI (OpenAI / Gemini)  ->  structured fields (JSON)
      |
      v
Python (Pandas)  ->  Excel report  /  SQL table
      |
      v
Email alert with the report
```

## Tech stack

Python, Pandas, OpenAI API, Gemini API, Excel, SQL, SMTP email

## My role

I designed and built the tool end to end: image intake, AI extraction, report output and alerts.

## Author

**Saurabh Kumar Sharma**, Automation Specialist  
[Portfolio](https://mrsaurabhkumarsharma.github.io) · [LinkedIn](https://www.linkedin.com/in/saurabh-sharma-7aa432416) · mrsaurabhkumarsharma@gmail.com
