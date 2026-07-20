# 📚 Instructor Performance and Course Quality Evaluation on EduPro

## 📖 Project Overview

This project presents a comprehensive data analytics framework for evaluating instructor performance and course quality on the EduPro online learning platform. The objective is to analyze instructor effectiveness, assess course quality, identify key performance indicators (KPIs), and provide actionable insights through an interactive Streamlit dashboard.

The analysis helps educational organizations identify high-performing instructors, understand the impact of teaching experience, improve course quality, and support data-driven decision-making.

---

## 🎯 Objectives

- Evaluate instructor performance using teacher ratings.
- Analyze course quality across different categories and levels.
- Study the relationship between teaching experience and instructor ratings.
- Compare instructor expertise with course performance.
- Analyze enrollment trends using transaction data.
- Develop an interactive dashboard for visual analytics.

---

## 📂 Dataset

The project uses three datasets:

### Teachers Dataset
- TeacherID
- TeacherName
- Age
- Gender
- Expertise
- YearsOfExperience
- TeacherRating

### Courses Dataset
- CourseID
- CourseName
- CourseCategory
- CourseType
- CourseLevel
- CoursePrice
- CourseDuration
- CourseRating

### Transactions Dataset
- TransactionID
- UserID
- CourseID
- TeacherID
- TransactionDate
- Amount
- PaymentMethod

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Streamlit
- Scikit-learn
- Jupyter Notebook

---

## 📊 Project Workflow

```
Teachers Dataset
        │
        ▼
Courses Dataset
        │
        ▼
Transactions Dataset
        │
        ▼
Data Cleaning
        │
        ▼
Data Integration
        │
        ▼
Exploratory Data Analysis (EDA)
        │
        ▼
KPI Calculation
        │
        ▼
Business Insights
        │
        ▼
Interactive Streamlit Dashboard
```

---

## 📈 Exploratory Data Analysis

The project includes:

- Teacher Rating Distribution
- Course Rating Distribution
- Age Distribution
- Gender Analysis
- Expertise Distribution
- Experience Distribution
- Experience vs Teacher Rating
- Experience vs Course Rating
- Teacher Rating vs Course Rating
- Course Category Analysis
- Course Level Analysis
- Revenue Analysis
- Payment Method Analysis
- Correlation Heatmap
- Top & Bottom Performing Instructors

---

## 📌 Key Performance Indicators (KPIs)

- Average Teacher Rating
- Average Course Rating
- Rating Consistency Index
- Experience Impact Score
- Enrollment Influence Ratio
- Total Revenue
- Total Teachers
- Total Courses
- Total Transactions

---

## 📊 Streamlit Dashboard Features

The interactive dashboard includes:

- Instructor Performance Leaderboard
- KPI Cards
- Sidebar Filters
- Expertise Filter
- Course Category Filter
- Course Level Filter
- Rating Range Slider
- Interactive Charts
- Correlation Heatmap
- Revenue Analysis
- Download Filtered Dataset

---

## 📁 Project Structure

```
EduPro-Instructor-Performance-Evaluation/
│
├── data/
│   ├── Teachers.csv
│   ├── Courses.csv
│   ├── Transactions.csv
│   └── EduPro_Cleaned.csv
│
├── notebooks/
│   └── EduPro_Analysis.ipynb
│
├── streamlit/
│   ├── app.py
│   └── requirements.txt
│
├── output/
│   ├── KPI_Report.csv
│   └── Teacher_Ranking.csv
│
├── images/
│   ├── dashboard.png
│   ├── teacher_rating.png
│   ├── course_rating.png
│   └── heatmap.png
│
├── README.md
├── LICENSE
└── .gitignore
```

---

## 🚀 Installation

Clone the repository

```bash
git clone https://github.com/yourusername/EduPro-Instructor-Performance-Evaluation.git
```

Navigate to the project folder

```bash
cd EduPro-Instructor-Performance-Evaluation
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Streamlit Dashboard

```bash
streamlit run app.py
```

The application will open automatically in your browser.

---

## 📌 Business Insights

The project enables organizations to:

- Identify top-performing instructors.
- Evaluate course quality across categories.
- Measure the impact of teaching experience.
- Monitor instructor performance using KPIs.
- Improve learner satisfaction through data-driven decisions.

---

## 🔮 Future Scope

- Machine Learning-based instructor performance prediction.
- Student feedback sentiment analysis.
- Real-time dashboard using live databases.
- AI-powered instructor recommendation system.
- Automated performance alerts.

---

## 👨‍💻 Author

**Padmavathi**

B.Tech – Robotics and Artificial Intelligence

Amrita Vishwa Vidyapeetham

---

## 📜 License

This project is developed for educational and internship purposes.