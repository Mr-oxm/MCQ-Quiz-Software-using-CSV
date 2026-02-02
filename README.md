# MCQ Quiz Application

A modern, feature-rich Multiple Choice Question (MCQ) quiz application built with Python and PyQt6. This desktop application provides an intuitive interface for taking quizzes, tracking scores, and reviewing mistakes.

![Python](https://img.shields.io/badge/python-3.10+-blue.svg)
![PyQt6](https://img.shields.io/badge/PyQt6-6.0+-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## ✨ Features

- **📁 CSV File Import**: Load quiz questions from CSV files with ease
- **🎨 Dark Theme UI**: Modern, eye-friendly dark theme interface
- **📊 Real-time Score Tracking**: Monitor your progress as you go through the quiz
- **🔄 Navigation**: Move back and forth between questions
- **✅ Instant Feedback**: See correct and incorrect answers immediately after submission
- **📝 Revision Tab**: Review all your mistakes in a dedicated revision section
- **💯 Progress Tracking**: View question progress and final score with percentage
- **🎯 User-Friendly**: Clean, intuitive interface with clear visual feedback

## 📸 Screenshots

### Main Quiz Interface
The application features a clean, dark-themed interface with clearly laid out questions and options.

### Revision Tab
After completing a quiz, review all your mistakes with highlighted correct and incorrect answers.

## 🚀 Getting Started

### Prerequisites

- Python 3.10 or higher
- PyQt6

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/mcq-quiz-app.git
   cd mcq-quiz-app
   ```

2. **Install dependencies**
   ```bash
   pip install PyQt6
   ```

3. **Run the application**
   ```bash
   python program.py
   ```

## 📦 Building Executable

You can create a standalone executable using PyInstaller:

1. **Install PyInstaller**
   ```bash
   pip install pyinstaller
   ```

2. **Build the executable**
   ```bash
   pyinstaller program.spec
   ```

3. **Find your executable**
   - The executable will be in the `dist/program/` folder
   - Run `program.exe` to start the application

## 📄 CSV File Format

The application expects CSV files in the following format:

```csv
Question text,Option 1,Option 2,Option 3,Option 4,Correct Answer Number
What is 2+2?,2,3,4,5,3
What is the capital of France?,London,Paris,Berlin,Madrid,2
```

**Format Requirements:**
- Each row represents one question
- Column 1: Question text
- Columns 2-5: Four answer options
- Column 6: Correct answer number (1-4)
- No header row required

### Example CSV

```csv
What is the largest planet?,Mars,Jupiter,Saturn,Earth,2
Who wrote Romeo and Juliet?,Charles Dickens,William Shakespeare,Jane Austen,Mark Twain,2
What is the speed of light?,300000 km/s,150000 km/s,450000 km/s,200000 km/s,1
```

## 🎮 How to Use

1. **Launch the Application**
   - Run the program
   - You'll see the main quiz interface

2. **Load a Quiz**
   - Click the "Load CSV File" button
   - Select your CSV file containing questions
   - The first question will appear automatically

3. **Take the Quiz**
   - Read the question and select an answer
   - Click "Submit" to check your answer
   - Green indicates correct, red indicates incorrect
   - Use "Next Question" to proceed
   - Use "Previous" to review previous questions

4. **Review Mistakes**
   - After completing the quiz, check the "Revision" tab
   - See all your mistakes with correct answers highlighted
   - Use this for learning and improvement

5. **Cancel or Start New Quiz**
   - Click "Cancel Quiz" to stop the current quiz
   - Load a new CSV file to start a different quiz

## 🛠️ Technical Details

### Built With

- **Python 3.10+**: Core programming language
- **PyQt6**: GUI framework for the desktop application
- **CSV**: Standard library for file handling

### Project Structure

```
mcq-quiz-app/
├── program.py          # Main application file
├── program.spec        # PyInstaller specification file
├── README.md           # This file
├── build/              # Build artifacts (generated)
└── dist/               # Distributable executable (generated)
```

### Key Components

- **MCQQuizApp**: Main application class
- **Dark Theme**: Custom dark theme implementation
- **Tab Widget**: Separate tabs for quiz and revision
- **Score Tracking**: Real-time score calculation
- **Mistake Logging**: Automatic tracking of incorrect answers

## 🎨 UI Features

- **Responsive Layout**: Adapts to different window sizes
- **Styled Buttons**: Distinct colors for different actions
  - Blue: Navigation (Next, Previous)
  - Green: Submit answers
  - Red: Cancel/Exit
- **Visual Feedback**: 
  - Hover effects on buttons and options
  - Color-coded answer feedback
  - Progress indicators

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Ideas for Contributions

- Add timer functionality
- Implement question shuffling
- Add support for images in questions
- Create a quiz builder interface
- Add export results to PDF/Excel
- Implement multiple quiz modes (timed, practice, exam)
- Add sound effects and animations
- Support for multiple languages

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🐛 Bug Reports

If you discover any bugs, please create an issue on GitHub with:
- Description of the bug
- Steps to reproduce
- Expected behavior
- Screenshots (if applicable)
- Your environment (OS, Python version, PyQt6 version)

## 💡 Feature Requests

Have an idea for a new feature? Open an issue with the tag "enhancement" and describe:
- The feature you'd like to see
- Why it would be useful
- Any implementation ideas

## 📧 Contact

For questions or feedback, please open an issue on GitHub.

## 🙏 Acknowledgments

- Built with [PyQt6](https://www.riverbankcomputing.com/software/pyqt/)
- Inspired by the need for a simple, effective quiz application
- Thanks to all contributors and users

## 📊 Roadmap

- [ ] Add question categories/tags
- [ ] Implement quiz history and statistics
- [ ] Add timed quiz mode
- [ ] Support for different question types (True/False, multiple correct answers)
- [ ] Cloud storage integration
- [ ] Mobile version
- [ ] Multi-language support
- [ ] Question difficulty levels

---

**Made with ❤️ using Python and PyQt6**

⭐ Star this repository if you find it helpful!
