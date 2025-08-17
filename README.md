# CS-499 Capstone: Enhanced Inventory Management System

**Student:** Andrei Shostak

## Project Overview

This repository contains the final artifact for my Computer Science Capstone project at Southern New Hampshire University. The project demonstrates my growth and proficiency across key areas of computer science by iteratively enhancing a single application from a simple command-line script into a robust, secure, and user-friendly desktop application.

The application is an Inventory Management System built in Python. It allows users to perform full CRUD (Create, Read, Update, Delete) operations on a product inventory, all managed through a clean Graphical User Interface (GUI).

---

## Core Competencies Demonstrated

This project showcases my skills in three critical domains:

### 1. Software Design and Engineering
*   **Architecture:** The final application is built using the **Model-View-Controller (MVC)** design pattern, which decouples the application's data logic, user interface, and control logic. This makes the application scalable, maintainable, and easy to test.
*   **Object-Oriented Programming (OOP):** The code is organized into logical classes (`Product`, `InventoryModel`, `InventoryView`, `MainController`), demonstrating an object-oriented approach to problem-solving.
*   **GUI Development:** The original command-line interface was replaced with a professional and intuitive GUI built using Python's `tkinter` library.

### 2. Algorithms and Data Structures
*   **Performance Optimization:** The original script used a Python `list` for in-memory storage, resulting in an inefficient **O(n) linear search** when checking for duplicate items. This was enhanced by using a `dictionary` (hash map), which improved the lookup time to **O(1) average-time complexity**, a monumental performance gain.

### 3. Databases and Security
*   **Data Persistence:** The initial, fragile CSV file storage was replaced with a robust **SQLite relational database**. This ensures data integrity, atomicity, and scalability.
*   **Security Mindset:** All database operations are performed using **parameterized queries** to prevent SQL injection vulnerabilities. This demonstrates a proactive, security-first approach to software development.

---

## How to Run the Application

### Prerequisites
*   Python 3.x
*   Tkinter (usually included with standard Python installations)

### Running the Enhanced Application
1.  Navigate to the `enhanced_final_inventory` directory.
2.  Run the main application file from your terminal:
    ```python
    python main.py
    ```
3.  The Inventory Management System GUI will launch.

### The Original Artifact
For comparison, the original procedural script can be found in the root directory: `original_inventory.py`.

---

## ePortfolio Components

This GitHub repository supports my full ePortfolio. The other required components can be found here or are linked below:

*   **Narratives:** The detailed narratives for each enhancement (`Software_Design_Narrative.docx`, etc.) are included in this repository.
*   **Professional Self-Assessment:** The `Professional_Self_Assessment.docx` file provides a holistic overview of my skills and career goals.
*   **Code Review Video:**
