import sys
import time
import random

from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton, QTextEdit,
    QVBoxLayout, QHBoxLayout, QGridLayout, QLineEdit,
    QMessageBox, QGroupBox, QProgressBar, QStackedWidget,
    QScrollArea, QSizePolicy
)
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QFont

from algorithm import *


class AlgorithmBattleGame(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Algorithm Battle Game")
        self.resize(1150, 760)
        self.setMinimumSize(1000, 680)

        self.default_array = [34, 7, 23, 32, 5, 62, 10, 45, 88, 12]
        self.player_hp = 100
        self.enemy_hp = 100
        self.score = 0
        self.level = 1
        self.enemies = ["Bug Beast", "Loop Dragon", "Data Phantom", "Code Monster", "Cyber Goblin"]
        self.enemy_name = random.choice(self.enemies)

        self.stack = QStackedWidget()
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.addWidget(self.stack)

        self.setStyleSheet(self.global_style())
        self.create_start_screen()
        self.create_game_screen()

    def global_style(self):
        return """
        QWidget {
            background-color: #07111f;
            color: white;
            font-family: Segoe UI, Arial;
        }
        QLabel {
            color: white;
        }
        QLineEdit {
            background-color: white;
            color: #111827;
            border-radius: 9px;
            padding: 8px;
            font-size: 13px;
            border: 2px solid #38bdf8;
        }
        QTextEdit {
            background-color: #020617;
            color: #dbeafe;
            border: 2px solid #38bdf8;
            border-radius: 12px;
            padding: 8px;
            font-size: 12px;
        }
        QGroupBox {
            border: 2px solid #334155;
            border-radius: 14px;
            margin-top: 12px;
            padding: 10px;
            font-size: 14px;
            font-weight: bold;
            color: #facc15;
        }
        QGroupBox::title {
            subcontrol-origin: margin;
            left: 14px;
            padding: 0 6px;
        }
        QPushButton {
            background-color: #2563eb;
            color: white;
            border: none;
            border-radius: 12px;
            padding: 8px;
            font-size: 12px;
            font-weight: bold;
        }
        QPushButton:hover {
            background-color: #facc15;
            color: black;
        }
        QProgressBar {
            border: 2px solid white;
            border-radius: 9px;
            text-align: center;
            height: 20px;
            font-weight: bold;
            background-color: #334155;
        }
        QProgressBar::chunk {
            border-radius: 7px;
            background-color: #22c55e;
        }
        """

    def create_start_screen(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setAlignment(Qt.AlignCenter)
        layout.setSpacing(20)

        title = QLabel("⚔️ ALGORITHM BATTLE GAME ⚔️")
        title.setAlignment(Qt.AlignCenter)
        title.setFont(QFont("Impact", 48))
        title.setStyleSheet("color: #facc15;")

        subtitle = QLabel("A Battle Arena Game for Algorithms")
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setFont(QFont("Segoe UI", 18, QFont.Bold))

        description = QLabel("Searching | Sorting | Recursion | Dynamic Programming | Greedy")
        description.setAlignment(Qt.AlignCenter)
        description.setFont(QFont("Segoe UI", 13))
        description.setStyleSheet("color: #94a3b8;")

        start_btn = QPushButton("START GAME")
        start_btn.setFixedSize(240, 60)
        start_btn.setStyleSheet("""
            QPushButton {
                background-color: #22c55e;
                color: white;
                border-radius: 18px;
                font-size: 22px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #facc15;
                color: black;
            }
        """)
        start_btn.clicked.connect(lambda: self.stack.setCurrentIndex(1))

        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addWidget(description)
        layout.addWidget(start_btn, alignment=Qt.AlignCenter)
        self.stack.addWidget(page)

    def create_game_screen(self):
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("border: none;")

        page = QWidget()
        scroll.setWidget(page)

        main = QVBoxLayout(page)
        main.setContentsMargins(18, 12, 18, 12)
        main.setSpacing(8)

        header = QHBoxLayout()
        title_box = QVBoxLayout()

        title = QLabel("⚔️ ALGORITHM BATTLE GAME ⚔️")
        title.setFont(QFont("Impact", 30))
        title.setStyleSheet("color: #facc15;")

        subtitle = QLabel("Player vs Enemy | Algorithm Speed Battle")
        subtitle.setFont(QFont("Segoe UI", 11, QFont.Bold))
        subtitle.setStyleSheet("color: #94a3b8;")

        title_box.addWidget(title)
        title_box.addWidget(subtitle)

        self.score_label = QLabel(f"Score: {self.score}")
        self.score_label.setAlignment(Qt.AlignCenter)
        self.score_label.setFixedSize(135, 44)
        self.score_label.setStyleSheet("background-color: #1e293b; border-radius: 12px; font-size: 14px; font-weight: bold;")

        self.level_label = QLabel(f"Level: {self.level}")
        self.level_label.setAlignment(Qt.AlignCenter)
        self.level_label.setFixedSize(135, 44)
        self.level_label.setStyleSheet("background-color: #7c3aed; border-radius: 12px; font-size: 14px; font-weight: bold;")

        header.addLayout(title_box)
        header.addStretch()
        header.addWidget(self.score_label)
        header.addWidget(self.level_label)
        main.addLayout(header)

        input_group = QGroupBox("Battle Input")
        input_layout = QGridLayout()
        input_layout.setColumnStretch(1, 1)

        input_layout.addWidget(QLabel("Array:"), 0, 0)
        self.array_input = QLineEdit()
        self.array_input.setText(",".join(map(str, self.default_array)))
        input_layout.addWidget(self.array_input, 0, 1)

        input_layout.addWidget(QLabel("Target / Number:"), 1, 0)
        self.target_input = QLineEdit()
        self.target_input.setPlaceholderText("Example: 23")
        input_layout.addWidget(self.target_input, 1, 1)

        input_group.setLayout(input_layout)
        main.addWidget(input_group)

        arena = QGroupBox("Battle Arena")
        arena_layout = QGridLayout()
        arena_layout.setColumnStretch(0, 2)
        arena_layout.setColumnStretch(1, 1)
        arena_layout.setColumnStretch(2, 2)

        player_title = QLabel("PLAYER")
        player_title.setAlignment(Qt.AlignCenter)
        player_title.setFont(QFont("Segoe UI", 14, QFont.Bold))
        player_title.setStyleSheet("color: #60a5fa;")

        self.enemy_title = QLabel(self.enemy_name.upper())
        self.enemy_title.setAlignment(Qt.AlignCenter)
        self.enemy_title.setFont(QFont("Segoe UI", 14, QFont.Bold))
        self.enemy_title.setStyleSheet("color: #f87171;")

        player_icon = QLabel("🧑‍💻")
        player_icon.setAlignment(Qt.AlignCenter)
        player_icon.setFont(QFont("Segoe UI Emoji", 42))
        player_icon.setMinimumHeight(80)
        player_icon.setStyleSheet("background-color: #2563eb; border-radius: 18px; padding: 12px;")

        enemy_icon = QLabel("👾")
        enemy_icon.setAlignment(Qt.AlignCenter)
        enemy_icon.setFont(QFont("Segoe UI Emoji", 42))
        enemy_icon.setMinimumHeight(80)
        enemy_icon.setStyleSheet("background-color: #7f1d1d; border-radius: 18px; padding: 12px;")

        vs = QLabel("VS")
        vs.setAlignment(Qt.AlignCenter)
        vs.setFont(QFont("Impact", 34))
        vs.setStyleSheet("color: #facc15;")

        self.player_bar = QProgressBar()
        self.player_bar.setRange(0, 100)
        self.player_bar.setValue(self.player_hp)
        self.player_bar.setFormat("Player HP: %p%")

        self.enemy_bar = QProgressBar()
        self.enemy_bar.setRange(0, 100)
        self.enemy_bar.setValue(self.enemy_hp)
        self.enemy_bar.setFormat("Enemy HP: %p%")
        self.enemy_bar.setStyleSheet("""
            QProgressBar {
                border: 2px solid white;
                border-radius: 9px;
                text-align: center;
                height: 20px;
                font-weight: bold;
                background-color: #334155;
            }
            QProgressBar::chunk {
                border-radius: 7px;
                background-color: #ef4444;
            }
        """)

        self.attack_label = QLabel("Choose your algorithm power!")
        self.attack_label.setAlignment(Qt.AlignCenter)
        self.attack_label.setFont(QFont("Segoe UI", 13, QFont.Bold))
        self.attack_label.setStyleSheet("color: #facc15;")
        self.attack_label.setWordWrap(True)

        arena_layout.addWidget(player_title, 0, 0)
        arena_layout.addWidget(vs, 0, 1, 2, 1)
        arena_layout.addWidget(self.enemy_title, 0, 2)
        arena_layout.addWidget(player_icon, 1, 0)
        arena_layout.addWidget(enemy_icon, 1, 2)
        arena_layout.addWidget(self.player_bar, 2, 0)
        arena_layout.addWidget(self.attack_label, 2, 1)
        arena_layout.addWidget(self.enemy_bar, 2, 2)
        arena.setLayout(arena_layout)
        main.addWidget(arena)

        bottom = QHBoxLayout()
        bottom.setSpacing(12)

        powers_column = QVBoxLayout()
        powers_column.setSpacing(6)

        powers_column.addWidget(self.make_power_group("Searching Powers", [
            ("Linear Search", self.linear_search_run),
            ("Binary Search", self.binary_search_run),
            ("Interpolation", self.interpolation_search_run),
        ], "#2563eb"))

        powers_column.addWidget(self.make_power_group("Sorting Powers", [
            ("Bubble Sort", self.bubble_sort_run),
            ("Selection Sort", self.selection_sort_run),
            ("Insertion Sort", self.insertion_sort_run),
            ("Quick Sort", self.quick_sort_run),
            ("Merge Sort", self.merge_sort_run),
        ], "#9333ea"))

        powers_column.addWidget(self.make_power_group("Advanced Powers", [
            ("Recursion", self.recursion_run),
            ("Dynamic Prog.", self.dp_run),
            ("Greedy", self.greedy_run),
        ], "#ca8a04"))

        powers_column.addWidget(self.make_power_group("Comparison Mode", [
            ("Compare Search", self.compare_searching),
            ("Compare Sort", self.compare_sorting),
            ("Full Info", self.full_comparison),
        ], "#dc2626"))

        log_column = QVBoxLayout()
        log_title = QLabel("Battle Log")
        log_title.setFont(QFont("Impact", 22))
        log_title.setStyleSheet("color: #facc15;")
        log_title.setAlignment(Qt.AlignCenter)

        self.output = QTextEdit()
        self.output.setReadOnly(True)
        self.output.setMinimumWidth(340)
        self.output.setMinimumHeight(270)
        self.output.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        log_column.addWidget(log_title)
        log_column.addWidget(self.output)

        bottom.addLayout(powers_column, 3)
        bottom.addLayout(log_column, 2)
        main.addLayout(bottom)

        self.stack.addWidget(scroll)
        self.log("Welcome to Algorithm Battle Game!")
        self.log("Player chooses an algorithm.")
        self.log("Enemy chooses a random algorithm.")
        self.log("The faster algorithm wins the round.")

    def make_power_group(self, title, buttons, color):
        group = QGroupBox(title)
        grid = QGridLayout()
        grid.setSpacing(6)

        for i, (text, func) in enumerate(buttons):
            btn = QPushButton(text)
            btn.clicked.connect(func)
            btn.setMinimumHeight(38)
            btn.setMinimumWidth(150)
            btn.setStyleSheet(f"""
                QPushButton {{
                    background-color: {color};
                    color: white;
                    border-radius: 10px;
                    font-size: 12px;
                    font-weight: bold;
                    padding: 6px;
                }}
                QPushButton:hover {{
                    background-color: #facc15;
                    color: black;
                }}
            """)
            grid.addWidget(btn, i // 3, i % 3)

        group.setLayout(grid)
        return group

    def get_array(self):
        try:
            return [int(x.strip()) for x in self.array_input.text().split(",") if x.strip()]
        except Exception:
            QMessageBox.warning(self, "Input Error", "Please enter valid array values separated by commas.")
            return None

    def get_target(self):
        try:
            return int(self.target_input.text())
        except Exception:
            QMessageBox.warning(self, "Input Error", "Please enter a valid target / number.")
            return None

    def log(self, text):
        self.output.append(text)

    def clear_log(self):
        self.output.clear()

    def attack_animation(self, power_name):
        self.attack_label.setText(f"{power_name} ATTACK!")
        QApplication.processEvents()
        QTimer.singleShot(700, lambda: self.attack_label.setText("Choose your algorithm power!"))

    def player_win_round(self, damage):
        self.enemy_hp = max(0, self.enemy_hp - damage)
        self.score += damage
        self.enemy_bar.setValue(self.enemy_hp)
        self.score_label.setText(f"Score: {self.score}")

        if self.enemy_hp == 0:
            self.level += 1
            self.level_label.setText(f"Level: {self.level}")
            self.enemy_name = random.choice(self.enemies)
            self.enemy_title.setText(self.enemy_name.upper())
            self.enemy_hp = 100
            self.enemy_bar.setValue(self.enemy_hp)
            QMessageBox.information(self, "Victory", f"You defeated the enemy!\nWelcome to Level {self.level}.")

    def enemy_win_round(self, damage):
        self.player_hp = max(0, self.player_hp - damage)
        self.player_bar.setValue(self.player_hp)

        if self.player_hp == 0:
            QMessageBox.information(self, "Game Over", "The enemy won the battle!\nThe game will restart.")
            self.player_hp = 100
            self.enemy_hp = 100
            self.score = 0
            self.level = 1
            self.enemy_name = random.choice(self.enemies)
            self.enemy_title.setText(self.enemy_name.upper())
            self.player_bar.setValue(self.player_hp)
            self.enemy_bar.setValue(self.enemy_hp)
            self.score_label.setText(f"Score: {self.score}")
            self.level_label.setText(f"Level: {self.level}")

    def battle_round(self, category, player_name, player_func, damage):
        arr = self.get_array()
        if arr is None:
            return

        self.clear_log()
        self.attack_animation(player_name)
        self.log(f"PLAYER used: {player_name}")

        if category == "search":
            target = self.get_target()
            if target is None:
                return

            enemy_algorithms = {
                "Linear Search": linear_search,
                "Binary Search": binary_search,
                "Interpolation Search": interpolation_search,
            }
            enemy_name, enemy_func = random.choice(list(enemy_algorithms.items()))

            start = time.perf_counter()
            player_result = player_func(arr, target)
            player_time = time.perf_counter() - start

            start = time.perf_counter()
            enemy_result = enemy_func(arr, target)
            enemy_time = time.perf_counter() - start

            self.log(f"ENEMY used: {enemy_name}")
            self.log("-" * 45)
            self.log(f"Player result index: {player_result}")
            self.log(f"Player time: {player_time:.10f} seconds")
            self.log(f"Enemy result index: {enemy_result}")
            self.log(f"Enemy time: {enemy_time:.10f} seconds")

            winner = "player" if player_time <= enemy_time else "enemy"

        elif category == "sort":
            enemy_algorithms = {
                "Bubble Sort": bubble_sort,
                "Selection Sort": selection_sort,
                "Insertion Sort": insertion_sort,
                "Quick Sort": quick_sort,
                "Merge Sort": merge_sort,
            }
            enemy_name, enemy_func = random.choice(list(enemy_algorithms.items()))

            start = time.perf_counter()
            player_result = player_func(arr)
            player_time = time.perf_counter() - start

            start = time.perf_counter()
            enemy_func(arr)
            enemy_time = time.perf_counter() - start

            self.log(f"ENEMY used: {enemy_name}")
            self.log("-" * 45)
            self.log(f"Player time: {player_time:.10f} seconds")
            self.log(f"Enemy time: {enemy_time:.10f} seconds")
            self.log(f"Sorted array: {player_result}")

            winner = "player" if player_time <= enemy_time else "enemy"

        else:
            target = self.get_target()
            if target is None:
                return

            enemy_time = random.uniform(0.000001, 0.000020)

            start = time.perf_counter()
            player_result = player_func(target)
            player_time = time.perf_counter() - start

            self.log("ENEMY used: Random Advanced Power")
            self.log("-" * 45)
            self.log(f"Player result: {player_result}")
            self.log(f"Player time: {player_time:.10f} seconds")
            self.log(f"Enemy time: {enemy_time:.10f} seconds")

            winner = "player" if player_time <= enemy_time else "enemy"

        self.log("-" * 45)
        if winner == "player":
            self.log("PLAYER WINS THIS ROUND!")
            self.player_win_round(damage)
        else:
            self.log("ENEMY WINS THIS ROUND!")
            self.enemy_win_round(15)
        self.log("-" * 45)

    def linear_search_run(self):
        self.battle_round("search", "Linear Search", linear_search, 22)

    def binary_search_run(self):
        self.battle_round("search", "Binary Search", binary_search, 26)

    def interpolation_search_run(self):
        self.battle_round("search", "Interpolation Search", interpolation_search, 26)

    def bubble_sort_run(self):
        self.battle_round("sort", "Bubble Sort", bubble_sort, 14)

    def selection_sort_run(self):
        self.battle_round("sort", "Selection Sort", selection_sort, 14)

    def insertion_sort_run(self):
        self.battle_round("sort", "Insertion Sort", insertion_sort, 16)

    def quick_sort_run(self):
        self.battle_round("sort", "Quick Sort", quick_sort, 25)

    def merge_sort_run(self):
        self.battle_round("sort", "Merge Sort", merge_sort, 25)

    def recursion_run(self):
        self.battle_round("advanced", "Recursion", factorial, 18)

    def dp_run(self):
        self.battle_round("advanced", "Dynamic Programming", fibonacci_dp, 22)

    def greedy_run(self):
        self.battle_round("advanced", "Greedy Algorithm", greedy_coin_change, 20)

    def compare_sorting(self):
        arr = self.get_array()
        if arr is None:
            return

        self.clear_log()
        self.log("SORTING ALGORITHMS COMPARISON")
        self.log("=" * 45)

        algorithms = {
            "Bubble Sort": bubble_sort,
            "Selection Sort": selection_sort,
            "Insertion Sort": insertion_sort,
            "Quick Sort": quick_sort,
            "Merge Sort": merge_sort,
        }

        best_name = ""
        best_time = float("inf")

        for name, func in algorithms.items():
            start = time.perf_counter()
            func(arr)
            end = time.perf_counter()
            elapsed = end - start
            self.log(f"{name}: {elapsed:.10f} seconds")
            if elapsed < best_time:
                best_time = elapsed
                best_name = name

        self.log("=" * 45)
        self.log(f"Fastest Sorting Algorithm: {best_name}")
        self.log(f"Best Time: {best_time:.10f} seconds")

    def compare_searching(self):
        arr = self.get_array()
        target = self.get_target()
        if arr is None or target is None:
            return

        self.clear_log()
        self.log("SEARCHING ALGORITHMS COMPARISON")
        self.log("=" * 45)

        algorithms = {
            "Linear Search": linear_search,
            "Binary Search": binary_search,
            "Interpolation Search": interpolation_search,
        }

        best_name = ""
        best_time = float("inf")

        for name, func in algorithms.items():
            start = time.perf_counter()
            index = func(arr, target)
            end = time.perf_counter()
            elapsed = end - start
            self.log(f"{name}: {elapsed:.10f} seconds | Index: {index}")
            if elapsed < best_time:
                best_time = elapsed
                best_name = name

        self.log("=" * 45)
        self.log(f"Fastest Searching Algorithm: {best_name}")
        self.log(f"Best Time: {best_time:.10f} seconds")

    def full_comparison(self):
        self.clear_log()
        self.log("Use Compare Search to compare searching algorithms.")
        self.log("Use Compare Sort to compare sorting algorithms.")
        self.log("Both modes show the fastest algorithm at the end.")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = AlgorithmBattleGame()
    window.show()
    sys.exit(app.exec())
