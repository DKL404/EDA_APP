# Auto EDA App User Guide

## Table of Contents
1. [Introduction](#1-introduction)
2. [Getting Started](#2-getting-started)
3. [User Interface Overview](#3-user-interface-overview)
4. [How to Use the App](#4-how-to-use-the-app)
5. [Troubleshooting](#5-troubleshooting)
6. [FAQs](#6-faqs)
7. [Contact Information](#7-contact-information)
8. [Document Revision/Version Control](#8-document-revisionversion-control)

## 1. Introduction
Welcome to the Auto EDA App, a tool designed to automate and simplify the Exploratory Data Analysis (EDA) process. This application leverages the power of Python, pandas, and Streamlit to provide a user-friendly interface for uploading data, performing data cleaning, generating EDA reports, and exporting the results.

## 2. Getting Started

### System Requirements:
- A web browser (Chrome, Firefox, or Edge recommended).
- Internet connection for accessing the online version of the app.

### Accessing the App:
The app is available online at [https://exe2003dkleda.streamlit.app/](https://exe2003dkleda.streamlit.app/). No installation is necessary; simply visit the URL to start using the app.

## 3. User Interface Overview

The interface is divided into two main sections:
- **Sidebar**: Where you upload data, select cleaning options, and generate EDA reports.
- **Main Area**: Displays data previews, EDA reports, and download buttons for reports and cleaned data.

## 4. How to Use the App

### Uploading Data:
- Go to the sidebar and use the file uploader to select and upload a CSV or Excel file.
- Once uploaded, the data will appear in the main area where you can review it.

### Data Cleaning & Conversion:
- In the sidebar, check options to remove duplicates and drop rows with NA values.
- Click 'Apply' to perform the cleaning operations.
- The Initial Data view will update instantly to show you the changes made, in addition to advising of changes processed.
- Similarly, for data type conversion, check the option for converting data types and use the dropdown to select the target field for type conversion:
- Next, choose the new file type and select the convert button:
- Once selected, the app will advise if the conversion has been successful as follows:

### Generating EDA Reports:
- Select the type of report you wish to generate (Explorative or Minimal).
- You can also specify particular columns you would like the EDA report to focus on with “Select Column for EDA”.
- Next, Click on 'Generate Report' to process your data and view the report in the main area.

### Exporting Data and Reports:
- Use the 'Download' buttons in the sidebar to save cleaned data and reports to your device.
- Selecting either of the download buttons will open up a windows dialogue box to enable savingto your device.

## 5. Troubleshooting

### Issue: Data not uploading.
**Solution:** Check your internet connection and ensure the file format is either CSV or Excel.

### Issue: Report not generating.
**Solution:** Ensure that the data is not empty and contains valid columns for analysis.

## 6. FAQs

**Q: How is my data secure when using the Auto EDA App?**

**A:**
- **Secure Uploads:** All data uploaded to the app are transmitted over HTTPS, which encrypts your data to prevent unauthorised access during transmission.
- **Data Handling Policies:** The application does not store any of your data permanently. Data files are temporarily held in memory only for the duration of the session and are automatically deleted once the session ends or when the user explicitly logs out or resets the session.
- **Privacy by Design:** Our application is designed with privacy in mind. We do not track or store user activities beyond what is necessary for the functioning of the app. No personal data is collected from the datasets you upload.
- **Compliance with Data Protection Regulations:** The app complies with major data protection regulations such as the General Data Protection Regulation (GDPR) ensuring that your data rights and privacy are respected.
- **Regular Security Audits:** We conduct regular security audits and vulnerability scans to ensure that our security measures are always up to date and effective against emerging threats.
- **User Access Controls:** Users are in full control of their data. You decide when to upload, process, and delete your data. The application provides clear options for managing data and reports generated during the session.

**Q: What file formats are supported?**
**A:** The app supports CSV and Excel file formats.

**Q: Can I use the app on my mobile device?**
**A:** Yes, the app is responsive and can be used on both desktop and mobile browsers.

## 7. Contact Information
Feedback is always welcome! For support or further inquiries, please contact:
Email: [dk446@exeter.ac.uk](mailto:dk446@exeter.ac.uk)

## 8. Document Revision/Version Control

| Date       | Version Number | Document Changes               |
|------------|----------------|--------------------------------|
| 06/04/2024 | 0.1            | First Draft of EDA App User Guide |

