import sys
import csv
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                           QHBoxLayout, QLabel, QPushButton, QFileDialog, 
                           QRadioButton, QButtonGroup, QMessageBox, QTabWidget,
                           QScrollArea, QFrame, QGridLayout, QSizePolicy)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont, QColor, QPalette

class MCQQuizApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("MCQ Quiz Application")
        self.setMinimumSize(900, 700)
        
        # Set dark theme
        self.apply_dark_theme()
        
        # Initialize variables
        self.questions = []
        self.current_question_index = 0
        self.score = 0
        self.mistakes = []  # Track mistakes for revision
        self.answered_questions = set()  # Track which questions have been answered
        
        # Create central widget and main layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(20, 20, 20, 20)
        
        # Create header with title and instructions
        header_label = QLabel("MCQ Quiz Application")
        header_label.setFont(QFont("Arial", 22, QFont.Weight.Bold))
        header_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(header_label)
        
        # Create tab widget for different sections
        self.tab_widget = QTabWidget()
        self.tab_widget.setStyleSheet("""
            QTabWidget::pane { 
                border: 1px solid #444;
                border-radius: 5px;
                padding: 10px;
            }
            QTabBar::tab {
                background-color: #333;
                color: #ddd;
                border: 1px solid #555;
                border-bottom: none;
                border-top-left-radius: 4px;
                border-top-right-radius: 4px;
                padding: 8px 15px;
                margin-right: 2px;
            }
            QTabBar::tab:selected {
                background-color: #444;
                border-bottom: none;
            }
            QTabBar::tab:hover {
                background-color: #3a3a3a;
            }
        """)
        main_layout.addWidget(self.tab_widget)
        
        # Create main quiz tab
        self.quiz_tab = QWidget()
        quiz_layout = QVBoxLayout(self.quiz_tab)
        quiz_layout.setSpacing(15)
        self.tab_widget.addTab(self.quiz_tab, "Quiz")
        
        # Create mistakes tab
        self.mistakes_tab = QWidget()
        mistakes_layout = QVBoxLayout(self.mistakes_tab)
        self.tab_widget.addTab(self.mistakes_tab, "Revision")
        
        # Create load button with styling
        self.load_button = QPushButton("Load CSV File")
        self.load_button.setFont(QFont("Arial", 12))
        self.load_button.setMinimumHeight(40)
        self.load_button.setStyleSheet("""
            QPushButton {
                background-color: #2980b9;
                color: white;
                border-radius: 5px;
                padding: 8px 15px;
            }
            QPushButton:hover {
                background-color: #3498db;
            }
            QPushButton:pressed {
                background-color: #1c6ea4;
            }
            QPushButton:disabled {
                background-color: #555;
                color: #888;
            }
        """)
        self.load_button.clicked.connect(self.load_csv)
        quiz_layout.addWidget(self.load_button)
        
        # Create question container with frame
        self.question_container = QFrame()
        self.question_container.setFrameShape(QFrame.Shape.StyledPanel)
        self.question_container.setStyleSheet("""
            QFrame {
                background-color: #2d2d2d;
                border-radius: 8px;
                border: 1px solid #444;
            }
        """)
        self.question_layout = QVBoxLayout(self.question_container)
        self.question_layout.setSpacing(15)
        self.question_layout.setContentsMargins(20, 20, 20, 20)
        quiz_layout.addWidget(self.question_container)
        self.question_container.setVisible(False)
        
        # Create question label
        self.question_label = QLabel()
        self.question_label.setFont(QFont("Arial", 14, QFont.Weight.Bold))
        self.question_label.setWordWrap(True)
        self.question_label.setStyleSheet("color: #e0e0e0;")
        self.question_layout.addWidget(self.question_label)
        
        # Create options
        self.options_group = QButtonGroup()
        self.option_buttons = []
        
        options_frame = QFrame()
        options_frame.setStyleSheet("""
            QRadioButton {
                color: #ddd;
                padding: 8px;
                border-radius: 4px;
                background-color: #3a3a3a;
                margin: 5px 0;
            }
            QRadioButton:hover {
                background-color: #444;
            }
            QRadioButton:checked {
                background-color: #2c3e50;
            }
        """)
        options_layout = QVBoxLayout(options_frame)
        options_layout.setSpacing(10)
        
        for i in range(4):
            option_button = QRadioButton()
            option_button.setFont(QFont("Arial", 12))
            self.option_buttons.append(option_button)
            self.options_group.addButton(option_button, i)
            options_layout.addWidget(option_button)
        
        self.question_layout.addWidget(options_frame)
        
        # Create navigation buttons
        nav_layout = QHBoxLayout()
        nav_layout.setSpacing(10)
        
        # Previous question button
        self.prev_button = QPushButton("Previous")
        self.prev_button.setFont(QFont("Arial", 11))
        self.prev_button.clicked.connect(self.prev_question)
        self.prev_button.setEnabled(False)
        self.prev_button.setStyleSheet(self.get_button_style("#7f8c8d"))
        nav_layout.addWidget(self.prev_button)
        
        # Submit button
        self.submit_button = QPushButton("Submit")
        self.submit_button.setFont(QFont("Arial", 11))
        self.submit_button.clicked.connect(self.check_answer)
        self.submit_button.setStyleSheet(self.get_button_style("#27ae60"))
        nav_layout.addWidget(self.submit_button)
        
        # Next button
        self.next_button = QPushButton("Next Question")
        self.next_button.setFont(QFont("Arial", 11))
        self.next_button.clicked.connect(self.next_question)
        self.next_button.setEnabled(False)
        self.next_button.setStyleSheet(self.get_button_style("#2980b9"))
        nav_layout.addWidget(self.next_button)
        
        # Cancel quiz button
        self.cancel_button = QPushButton("Cancel Quiz")
        self.cancel_button.setFont(QFont("Arial", 11))
        self.cancel_button.clicked.connect(self.cancel_quiz)
        self.cancel_button.setStyleSheet(self.get_button_style("#c0392b"))
        nav_layout.addWidget(self.cancel_button)
        
        self.question_layout.addLayout(nav_layout)
        
        # Create progress and score frame
        stats_frame = QFrame()
        stats_frame.setStyleSheet("""
            QFrame {
                background-color: #2c3e50;
                border-radius: 5px;
                padding: 5px;
            }
            QLabel {
                color: white;
            }
        """)
        stats_layout = QHBoxLayout(stats_frame)
        
        # Create progress label
        self.progress_label = QLabel()
        self.progress_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.progress_label.setFont(QFont("Arial", 12))
        stats_layout.addWidget(self.progress_label)
        
        # Create score label
        self.score_label = QLabel()
        self.score_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.score_label.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        stats_layout.addWidget(self.score_label)
        
        self.question_layout.addWidget(stats_frame)
        
        # Setup mistakes tab
        self.setup_mistakes_tab()
        
    def apply_dark_theme(self):
        # Set application-wide dark theme
        dark_palette = QPalette()
        dark_palette.setColor(QPalette.ColorRole.Window, QColor(53, 53, 53))
        dark_palette.setColor(QPalette.ColorRole.WindowText, QColor(255, 255, 255))
        dark_palette.setColor(QPalette.ColorRole.Base, QColor(42, 42, 42))
        dark_palette.setColor(QPalette.ColorRole.AlternateBase, QColor(66, 66, 66))
        dark_palette.setColor(QPalette.ColorRole.ToolTipBase, QColor(53, 53, 53))
        dark_palette.setColor(QPalette.ColorRole.ToolTipText, QColor(255, 255, 255))
        dark_palette.setColor(QPalette.ColorRole.Text, QColor(255, 255, 255))
        dark_palette.setColor(QPalette.ColorRole.Button, QColor(53, 53, 53))
        dark_palette.setColor(QPalette.ColorRole.ButtonText, QColor(255, 255, 255))
        dark_palette.setColor(QPalette.ColorRole.Link, QColor(42, 130, 218))
        dark_palette.setColor(QPalette.ColorRole.Highlight, QColor(42, 130, 218))
        dark_palette.setColor(QPalette.ColorRole.HighlightedText, QColor(0, 0, 0))
        
        self.setPalette(dark_palette)
        
    def get_button_style(self, base_color):
        return f"""
            QPushButton {{
                background-color: {base_color};
                color: white;
                border-radius: 4px;
                padding: 8px 15px;
                min-height: 30px;
            }}
            QPushButton:hover {{
                background-color: {base_color}dd;
            }}
            QPushButton:pressed {{
                background-color: {base_color}aa;
            }}
            QPushButton:disabled {{
                background-color: #555;
                color: #888;
            }}
        """
    
    def setup_mistakes_tab(self):
        layout = self.mistakes_tab.layout()
        
        # Add header
        header_label = QLabel("Review Your Mistakes")
        header_label.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        header_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(header_label)
        
        # Create scroll area for mistakes
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setStyleSheet("""
            QScrollArea {
                border: 1px solid #444;
                border-radius: 5px;
                background-color: #2d2d2d;
            }
            QScrollBar:vertical {
                border: none;
                background: #333;
                width: 10px;
                margin: 0px;
            }
            QScrollBar::handle:vertical {
                background: #666;
                min-height: 20px;
                border-radius: 5px;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
        """)
        
        self.mistakes_container = QWidget()
        self.mistakes_layout = QVBoxLayout(self.mistakes_container)
        self.mistakes_layout.setSpacing(15)
        self.mistakes_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        
        scroll_area.setWidget(self.mistakes_container)
        layout.addWidget(scroll_area)
        
        # Add placeholder text
        self.no_mistakes_label = QLabel("No mistakes to review yet. Complete a quiz to see your mistakes here.")
        self.no_mistakes_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.no_mistakes_label.setFont(QFont("Arial", 12))
        self.no_mistakes_label.setStyleSheet("color: #888;")
        self.mistakes_layout.addWidget(self.no_mistakes_label)
        
    def load_csv(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Open CSV File", "", "CSV Files (*.csv);;All Files (*)"
        )
        
        if file_path:
            try:
                with open(file_path, 'r', newline='', encoding='utf-8') as file:
                    csv_reader = csv.reader(file)
                    self.questions = []
                    for row in csv_reader:
                        if len(row) == 6:  # question, 4 choices, answer number
                            question = row[0]
                            choices = row[1:5]
                            answer = int(row[5])
                            if 1 <= answer <= 4:
                                self.questions.append({
                                    'question': question,
                                    'choices': choices,
                                    'answer': answer
                                })
                
                if self.questions:
                    self.current_question_index = 0
                    self.score = 0
                    self.mistakes = []
                    self.answered_questions = set()
                    self.display_question()
                    self.question_container.setVisible(True)
                    self.load_button.setEnabled(False)
                    self.tab_widget.setCurrentIndex(0)  # Switch to quiz tab
                    
                    # Clear mistakes tab
                    self.update_mistakes_tab()
                else:
                    QMessageBox.warning(self, "Error", "No valid questions found in the CSV file.")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to load CSV file: {str(e)}")
    
    def display_question(self):
        if 0 <= self.current_question_index < len(self.questions):
            question_data = self.questions[self.current_question_index]
            
            # Reset button states and styles
            for button in self.option_buttons:
                button.setChecked(False)
                button.setStyleSheet("")
                button.setEnabled(True)
            
            # Set question text
            self.question_label.setText(f"Question {self.current_question_index + 1}: {question_data['question']}")
            
            # Set options text
            for i, choice in enumerate(question_data['choices']):
                self.option_buttons[i].setText(f"{i + 1}. {choice}")
            
            # Update progress
            self.progress_label.setText(f"Question {self.current_question_index + 1} of {len(self.questions)}")
            self.score_label.setText(f"Score: {self.score}/{len(self.questions)}")
            
            # Enable/disable navigation buttons
            self.prev_button.setEnabled(self.current_question_index > 0)
            
            # If question was already answered, show the answer
            if self.current_question_index in self.answered_questions:
                self.show_answer(False)
            else:
                # Reset buttons for new question
                self.submit_button.setEnabled(True)
                self.next_button.setEnabled(False)
    
    def check_answer(self):
        selected_button = self.options_group.checkedButton()
        if not selected_button:
            QMessageBox.information(self, "No Selection", "Please select an answer.")
            return
        
        self.show_answer(True)
    
    def show_answer(self, is_new_answer=True):
        question_data = self.questions[self.current_question_index]
        correct_answer = question_data['answer']
        
        # Mark this question as answered
        self.answered_questions.add(self.current_question_index)
        
        # If this is a new answer (not just navigating to an already answered question)
        if is_new_answer:
            selected_button = self.options_group.checkedButton()
            selected_index = self.options_group.id(selected_button) + 1
            
            # Check if answer is correct and update score
            if selected_index == correct_answer:
                self.score += 1
            else:
                # Add to mistakes for revision
                self.mistakes.append({
                    'question_index': self.current_question_index,
                    'question': question_data['question'],
                    'choices': question_data['choices'],
                    'selected': selected_index,
                    'correct': correct_answer
                })
                self.update_mistakes_tab()
        
        # Disable all options and submit button
        for button in self.option_buttons:
            button.setEnabled(False)
        self.submit_button.setEnabled(False)
        
        # Show correct and incorrect answers
        for i, button in enumerate(self.option_buttons):
            if i + 1 == correct_answer:
                button.setStyleSheet("background-color: #27ae60; color: white; font-weight: bold;")
            elif is_new_answer and self.options_group.button(i) == self.options_group.checkedButton() and i + 1 != correct_answer:
                button.setStyleSheet("background-color: #c0392b; color: white;")
            else:
                button.setStyleSheet("background-color: #3a3a3a; color: #aaa;")
        
        # Update score
        self.score_label.setText(f"Score: {self.score}/{len(self.questions)}")
        
        # Enable next button if there are more questions
        if self.current_question_index < len(self.questions) - 1:
            self.next_button.setEnabled(True)
        else:
            self.next_button.setText("Finish Quiz")
            self.next_button.setEnabled(True)
    
    def prev_question(self):
        if self.current_question_index > 0:
            self.current_question_index -= 1
            self.display_question()
    
    def next_question(self):
        if self.current_question_index < len(self.questions) - 1:
            self.current_question_index += 1
            self.display_question()
        else:
            # Quiz completed
            self.finish_quiz()
    
    def finish_quiz(self):
        # Quiz completed
        self.question_container.setVisible(False)
        self.load_button.setEnabled(True)
        
        # Show final score
        percentage = (self.score / len(self.questions)) * 100
        message = f"Quiz completed!\n\nFinal Score: {self.score}/{len(self.questions)} ({percentage:.1f}%)"
        
        if self.mistakes:
            message += f"\n\nYou made {len(self.mistakes)} mistakes. Check the Revision tab to review them."
            # Switch to mistakes tab
            self.tab_widget.setCurrentIndex(1)
        
        QMessageBox.information(self, "Quiz Completed", message)
        
        # Reset for new quiz
        self.next_button.setText("Next Question")
    
    def cancel_quiz(self):
        if len(self.answered_questions) > 0:
            reply = QMessageBox.question(
                self, 
                "Cancel Quiz", 
                "Are you sure you want to cancel the current quiz?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
                QMessageBox.StandardButton.No
            )
            
            if reply == QMessageBox.StandardButton.Yes:
                self.question_container.setVisible(False)
                self.load_button.setEnabled(True)
                
                # If some questions were answered, update the mistakes tab
                if self.mistakes:
                    self.update_mistakes_tab()
        else:
            self.question_container.setVisible(False)
            self.load_button.setEnabled(True)
    
    def update_mistakes_tab(self):
        # Clear existing widgets
        for i in reversed(range(self.mistakes_layout.count())):
            widget = self.mistakes_layout.itemAt(i).widget()
            if widget:
                widget.deleteLater()
        
        if not self.mistakes:
            # Show placeholder text
            self.no_mistakes_label = QLabel("No mistakes to review yet. Complete a quiz to see your mistakes here.")
            self.no_mistakes_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            self.no_mistakes_label.setFont(QFont("Arial", 12))
            self.no_mistakes_label.setStyleSheet("color: #888;")
            self.mistakes_layout.addWidget(self.no_mistakes_label)
            return
        
        # Add header
        header_label = QLabel(f"Review Your Mistakes ({len(self.mistakes)})")
        header_label.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        header_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.mistakes_layout.addWidget(header_label)
        
        # Add each mistake
        for i, mistake in enumerate(self.mistakes):
            mistake_frame = QFrame()
            mistake_frame.setFrameShape(QFrame.Shape.StyledPanel)
            mistake_frame.setStyleSheet("""
                QFrame {
                    background-color: #2d2d2d;
                    border-radius: 8px;
                    border: 1px solid #444;
                    padding: 10px;
                    margin: 5px 0;
                }
            """)
            mistake_layout = QVBoxLayout(mistake_frame)
            
            # Question number and text
            question_label = QLabel(f"Question {mistake['question_index'] + 1}: {mistake['question']}")
            question_label.setFont(QFont("Arial", 12, QFont.Weight.Bold))
            question_label.setWordWrap(True)
            question_label.setStyleSheet("color: #e0e0e0;")
            mistake_layout.addWidget(question_label)
            
            # Options
            for j, choice in enumerate(mistake['choices']):
                option_label = QLabel(f"{j + 1}. {choice}")
                option_label.setFont(QFont("Arial", 11))
                option_label.setWordWrap(True)
                
                # Style based on correct/incorrect
                if j + 1 == mistake['correct']:
                    option_label.setStyleSheet("color: #2ecc71; font-weight: bold; padding: 5px; background-color: #27ae6033; border-radius: 3px;")
                elif j + 1 == mistake['selected']:
                    option_label.setStyleSheet("color: #e74c3c; text-decoration: line-through; padding: 5px; background-color: #c0392b33; border-radius: 3px;")
                else:
                    option_label.setStyleSheet("color: #bbb; padding: 5px;")
                
                mistake_layout.addWidget(option_label)
            
            # Add explanation
            explanation = QLabel(f"You selected option {mistake['selected']}, but the correct answer was option {mistake['correct']}.")
            explanation.setStyleSheet("color: #f39c12; font-style: italic; margin-top: 5px;")
            mistake_layout.addWidget(explanation)
            
            self.mistakes_layout.addWidget(mistake_frame)
            
            # Add spacer between mistakes
            if i < len(self.mistakes) - 1:
                spacer = QWidget()
                spacer.setFixedHeight(10)
                self.mistakes_layout.addWidget(spacer)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MCQQuizApp()
    window.show()
    sys.exit(app.exec())