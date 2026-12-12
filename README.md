# 📊 Advanced Financial Control System

This is a modern desktop application for personal financial management and control, developed in **Python**. The system employs a robust architecture consisting of a local relational database, automated accounting business rules, and a rich, responsive, and dynamic graphical user interface (GUI).

**Language:** English | [Português](README_pt.md)

## 🛠️ Technologies Used

*   **Python 3.14** (Core language)
*   **CustomTkinter**: A modern GUI framework with native support for dark/light modes and custom scrollable components.
*   **SQLModel / SQLAlchemy**: Object-Relational Mapping (ORM) for secure and stable database interactions.
*   **SQLite**: A lightweight, file-based relational database.
*   **ReportLab**: Generation of executive PDF reports featuring striped tables, dynamic coloring, and consolidated accounting summaries.
*   **Matplotlib**: Rendering of horizontal bar charts with angled labels to visualize the distribution of active balances.
*   **PyInstaller**: Packaging of the entire ecosystem into standalone executables for distribution on Windows (`.exe`) and Linux.

## 💡 Credits and Co-Pilot Development

### 🎬 Base Project and Inspiration
This software was built upon the conceptual foundation and inspiration of **Project 1** from the **[Python Puro](https://youtube.com)** YouTube channel (available via the channel's public Notion roadmap). Special thanks to the channel for providing the initial terminal-based logic structured in SQLModel, which served as the seed for this system.

### 🤖 Strategic Co-Pilot
The structural evolution, expansion of business rules, and the complete transition from a terminal-based interface to a modern GUI were developed with the strategic assistance of **Google Gemini**, acting in a *pair programming* capacity. 

AI played a direct role in:
*   Refactoring legacy terminal scripts for the **CustomTkinter** graphical ecosystem.
*   Creating dynamic interface components (custom drop-down menus with native mouse-scroll support and focus-locking mechanisms to prevent floating windows from losing focus).
*   Structuring the mathematical logic for automatically breaking down installment-based expenses (ensuring precise cent-level distribution in the final installment) and batch-generating 12-month recurring charges.
*   Handling string processing and converting currency masks to the Brazilian standard (using periods for thousands and commas for decimals).

## 🚀 Features and Business Rules

1.  **Overview (Optimized Dashboard)**:
    *   Real-time recalculation and display of combined net worth. 
    *   **Elastic Layout**: A central account container that expands vertically to maximize data visibility, with action buttons and charts harmoniously positioned at the bottom. 
    *   In-line direct editing grid (modify bank details or balances and save instantly by pressing the `Enter` key). 
    *   A unified pop-up for **Creating a New Account**—featuring an absolute focus lock (`grab_set`)—which automatically generates an opening entry in the history if the initial balance is greater than R$ 0.00. 
    *   **Delete Account** and **Manage Categories** functions, equipped with drop-down selection menus and protected by **integrity constraints** (preventing removal if the bank or category has any associated transaction history).
2.  **New Transaction (Advanced Workflows)**:
    *   Fields with dynamic drop-down menus that display the current, actual balances for each institution, formatted according to the Brazilian standard (`1,500.00`). *   **Installment Purchase**: Automatically breaks down future expenses month by month, appending the suffix `(installment X of X)` to the transaction description (an intelligent mechanism exclusive to "Expense" entries). 
    *   **Recurring Billing**: Automatically replicates a selected transaction for 12 consecutive months, appending the suffix `(Recurring X/12)`.
3.  **Interbank Transfers**:
    *   Secure movement of funds between accounts, with validation checks to prevent identical source and destination accounts.
4.  **Dynamic Statement (Auditing and Control)**:
    *   Advanced chronological filter that displays transactions in the traditional, natural order (from the **oldest transaction at the top to the newest at the bottom**). 
    *   Direct editing of any cell in the transaction history—changing the bank, category, or type via integrated row dropdowns automatically recalculates and updates balances within the SQLite database. 
    *   Individual delete button for each row: removes the transaction immediately and updates the associated balance in real time.
5.  **Reconciliation and Accounting Lock**:
    *   The audit engine automatically recalculates bank balances from the beginning up to the current date, running entirely in the background. 
    *   **Chronological Lock**: Transactions, installments, or recurring entries scheduled for future dates are preserved in the statement but excluded from the current day's balance; they are automatically incorporated only once their scheduled date is reached.
6.  **Advanced Dual Export**:
    *   **Excel (CSV)**: Produces a structured file with delimiters compatible with spreadsheet software. 
    *   **PDF Report**: Generates a professional executive document featuring alternating row colors (zebra striping), color-coded transactions (green for inflows, red for outflows), footers with dynamic pagination, and a summary panel showing the final net balance for the period.

## 📦 How to Install and Run

### Prerequisites
Ensure that Python is installed on your machine. If you are using Linux, you will also need the Tkinter package (`sudo apt install python3-tk`).

1.  Clone this repository to your machine:
    ```bash
    git clone https://github.com
    cd repository-name
    ```
2.  Install all the necessary libraries for the ecosystem:
    ```bash
    pip install customtkinter sqlmodel matplotlib reportlab pyinstaller
    ```
3.  Run the application using the main entry-point file:
    ```bash
    python main.py
    ```