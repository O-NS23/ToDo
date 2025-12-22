# ToDo List Full-Stack App

A modern ToDo List application built with Flask (Python) backend and React (JS) frontend.  
Features advanced scheduling, real-time analytics, status-based task coloring, and user-friendly design.

---

## 🚀 Features

- Add tasks with a date/time picker and details field.
- Live clock displays current date & time; tasks are colored dynamically:
  - **Blue:** future tasks (to do)
  - **Green:** completed tasks (success)
  - **Red:** overdue/incomplete tasks.
- Check/uncheck to mark as completed.
- Separate display of completed and active/pending tasks.
- Edit tasks, filter tables by status.
- Analytics dashboard using a pie chart, showing breakdowns of task status.

---

## 🛠 Technologies Used

- **Frontend:** React, Axios, Chart.js, react-chartjs-2
- **Backend:** Flask, Flask-CORS, Flask-SQLAlchemy
- **UI/CSS:** Responsive table, colored rows, status bars, styled inputs

---

## 🗂️ Folder Structure

project-root/   
├── src/ # Flask backend   
│ ├── app.py   
│ └── venv/   
├── frontend/ # React frontend   
│ ├── src/   
│ │ ├── App.jsx   
│ │ ├── Analytics.jsx   
│ │ ├── App.css   
│ ├── package.json   
│ └── ...   
└── README.md   

_Access frontend at http://localhost:3000_

---

## ✅ How To Use

1. **Add Tasks:** Select date & time with the picker, type your task details, add it.
2. **Table Status:**  
   - Blue = future (to do)  
   - Green = completed (at any time)  
   - Red = overdue/incomplete
3. **Complete/Edit:**  
   - Check tasks to mark completed (they move to the "Completed Tasks" section).
   - Edit tasks by clicking the edit icon.
4. **Analytics:**  
   - See a real-time pie chart summary.
   - Green: count of completed,  
   - Red: count of overdue/incomplete,  
   - Blue: count of future/pending.

---

## 🎨 Status Color Logic

| Status                     | Color   | Table Row Class      |
|----------------------------|---------|----------------------|
| Task yet to do (future)    | Blue    | .row-yet             |
| Task completed (success)   | Green   | .row-completed       |
| Time passed not completed  | Red     | .row-missed          |

---

## 📋 Example Code Snippets

### App.jsx (Partial)

