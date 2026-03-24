# 💻 LapGuide - Laptop Recommendation System

## 📌 Overview
LapGuide is an AI-based laptop recommendation system that helps users choose the best laptop based on their profession and budget. It simplifies the decision-making process by providing personalized suggestions along with specifications, pros, and cons.

---

## 🎯 Problem Statement
Choosing the right laptop is difficult due to the availability of numerous options with different specifications and prices. Many users, especially students and beginners, lack proper guidance and often make incorrect purchasing decisions.

This project solves this problem by recommending suitable laptops based on user needs.

---

## 🚀 Features
- Profession-based recommendations (Student, Teacher, Office Worker)
- Budget-based filtering
- Top 3 laptop suggestions
- Detailed specifications display
- Pros and cons of each laptop
- Display size recommendation (⭐ 15.6 inch)
- Real-world warning about weight and battery life

---

## 🧠 Working Principle
The system uses a **rule-based AI approach**:
1. Takes user input (profession + budget)
2. Filters laptops within budget
3. Assigns scores based on:
   - RAM
   - GPU
   - Processor
   - Weight
4. Sorts laptops by score
5. Displays top 3 recommendations

---

## 🛠️ Technologies Used
- Python
- Pandas
- Streamlit

---

 ## 📁 Project Structure
LapGuide Intelligent Laptop System/
│
├── app.py
├── recommender.py
├── laptops.csv
├── README.md
