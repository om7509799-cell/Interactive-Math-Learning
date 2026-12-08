# -*- coding: utf-8 -*-
"""واجهة رسومية تفاعلية لتعليم أساسيات الرياضيات - الصف الرابع الابتدائي.
تحتاج إلى Python مع Tkinter (متوفر عادةً مع Python على Windows).
"""

import json
import tkinter as tk
from tkinter import messagebox
from pathlib import Path

RESULTS_FILE = Path(__file__).with_name("results.json")

LESSONS = {
    "الجمع": {
        "definition": "الجمع هو ضم عدد إلى عدد آخر لمعرفة المجموع.",
        "example": "5 + 3 = 8",
        "detail": "عند جمع 5 و3 نبدأ من 5 ونعد ثلاث خطوات: 6، 7، 8."
    },
    "الطرح": {
        "definition": "الطرح هو إنقاص عدد من عدد آخر لمعرفة الباقي.",
        "example": "9 - 4 = 5",
        "detail": "عند طرح 4 من 9 نرجع أربع خطوات: 8، 7، 6، 5."
    },
    "الضرب": {
        "definition": "الضرب هو جمع العدد نفسه عدة مرات.",
        "example": "3 × 4 = 12",
        "detail": "أي أن 3 × 4 تعني 3 + 3 + 3 + 3 = 12."
    },
    "القسمة": {
        "definition": "القسمة هي توزيع العدد إلى مجموعات متساوية.",
        "example": "12 ÷ 3 = 4",
        "detail": "عند توزيع 12 شيئًا على 3 مجموعات بالتساوي، يكون في كل مجموعة 4."
    },
}

OBJECTIVES = [
    "توضيح معنى الجمع والطرح والضرب والقسمة.",
    "فهم أمثلة بسيطة على العمليات الحسابية الأربع.",
    "حل أسئلة قصيرة واختيار الإجابة الصحيحة.",
    "مراجعة الخطأ والاستفادة من التغذية الراجعة.",
]

QUESTIONS = [
    ("كم يساوي 5 + 3؟", ["7", "8", "9"], 1,
     "5 + 3 = 8؛ لأن إضافة 3 إلى 5 تعطينا 8."),
    ("كم يساوي 10 - 4؟", ["6", "5", "7"], 0,
     "10 - 4 = 6؛ لأننا ننقص أربعة من عشرة."),
    ("كم يساوي 3 × 4؟", ["7", "10", "12"], 2,
     "3 × 4 = 12؛ أي 3 + 3 + 3 + 3."),
    ("كم يساوي 20 ÷ 5؟", ["2", "4", "5"], 1,
     "20 ÷ 5 = 4؛ لأن 5 × 4 = 20."),
    ("كم يساوي 6 + 7؟", ["13", "12", "14"], 0,
     "6 + 7 = 13."),
]

BG = "#F4F7FB"
NAVY = "#20345B"
BLUE = "#3976C6"
LIGHT_BLUE = "#E7F0FC"
WHITE = "#FFFFFF"
GREEN = "#27845B"
ORANGE = "#D97706"


def load_best_score():
    try:
        data = json.loads(RESULTS_FILE.read_text(encoding="utf-8"))
        return int(data.get("best_score", 0))
    except (OSError, ValueError, TypeError, json.JSONDecodeError):
        return 0


def save_best_score(score):
    try:
        RESULTS_FILE.write_text(
            json.dumps({"best_score": score}, ensure_ascii=False, indent=2),
            encoding="utf-8"
        )
        return True
    except OSError:
        return False


class MathLearningApp:
    def __init__(self, root):
        self.root = root
        self.root.title("البرمجية التعليمية التفاعلية - الرياضيات")
        self.root.geometry("820x650")
        self.root.minsize(680, 560)
        self.root.configure(bg=BG)
        self.student_name = "متعلمة"
        self.question_index = 0
        self.score = 0
        self.answer_var = tk.StringVar(value="")
        self.current_feedback = ""
        self.show_welcome()

    def clear(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def make_header(self, subtitle="لتعليم أساسيات الرياضيات - الصف الرابع الابتدائي"):
        header = tk.Frame(self.root, bg=NAVY, padx=22, pady=18)
        header.pack(fill="x")
        tk.Label(
            header, text="البرمجية التعليمية التفاعلية",
            font=("Arial", 21, "bold"), bg=NAVY, fg=WHITE,
            anchor="e"
        ).pack(fill="x")
        tk.Label(
            header, text=subtitle, font=("Arial", 11),
            bg=NAVY, fg="#DCE8FA", anchor="e"
        ).pack(fill="x", pady=(5, 0))

    def make_card(self):
        card = tk.Frame(self.root, bg=WHITE, padx=28, pady=25,
                        highlightthickness=1, highlightbackground="#DCE4EF")
        card.pack(fill="both", expand=True, padx=28, pady=24)
        return card

    def make_button(self, parent, text, command, color=BLUE, width=22):
        return tk.Button(
            parent, text=text, command=command,
            font=("Arial", 13, "bold"), bg=color, fg=WHITE,
            activebackground=color, activeforeground=WHITE,
            relief="flat", cursor="hand2", padx=12, pady=10,
            width=width
        )

    def show_welcome(self):
        self.clear()
        self.make_header("تعلمي العمليات الحسابية بطريقة سهلة وتفاعلية")
        card = self.make_card()
        tk.Label(card, text="أهلاً بكِ في عالم الرياضيات",
                 font=("Arial", 22, "bold"), bg=WHITE, fg=NAVY).pack(pady=(15, 12))
        tk.Label(card, text="اكتبي اسم المتعلمة للبدء:",
                 font=("Arial", 14), bg=WHITE, fg=NAVY).pack(pady=8)
        self.name_entry = tk.Entry(card, font=("Arial", 16), justify="center",
                                   relief="solid", bd=1, width=25)
        self.name_entry.pack(pady=10, ipady=8)
        self.name_entry.insert(0, "متعلمة")
        self.make_button(card, "ابدئي التعلم", self.start_app, GREEN, 18).pack(pady=18)
        tk.Label(card, text="الدروس: الجمع • الطرح • الضرب • القسمة",
                 font=("Arial", 12), bg=WHITE, fg=BLUE).pack(pady=8)

    def start_app(self):
        name = self.name_entry.get().strip()
        self.student_name = name or "متعلمة"
        self.show_home()

    def show_home(self):
        self.clear()
        self.make_header(f"أهلاً بكِ يا {self.student_name}!")
        card = self.make_card()
        tk.Label(card, text="اختاري ما تريدين تعلمه",
                 font=("Arial", 19, "bold"), bg=WHITE, fg=NAVY).pack(pady=(0, 18))
        grid = tk.Frame(card, bg=WHITE)
        grid.pack()
        buttons = [
            ("الأهداف التعليمية", self.show_objectives, NAVY),
            ("درس الجمع", lambda: self.show_lesson("الجمع"), BLUE),
            ("درس الطرح", lambda: self.show_lesson("الطرح"), BLUE),
            ("درس الضرب", lambda: self.show_lesson("الضرب"), BLUE),
            ("درس القسمة", lambda: self.show_lesson("القسمة"), BLUE),
            ("اختبار الرياضيات", self.start_quiz, GREEN),
            ("معلومات عن البرمجية", self.show_about, ORANGE),
        ]
        for i, (label, command, color) in enumerate(buttons):
            btn = self.make_button(grid, label, command, color, 19)
            btn.grid(row=i // 2, column=i % 2, padx=9, pady=9, sticky="ew")
        tk.Label(card, text=f"أفضل نتيجة محفوظة: {load_best_score()} من {len(QUESTIONS)}",
                 font=("Arial", 11), bg=WHITE, fg="#53657D").pack(pady=(18, 0))

    def add_back_button(self, parent=None):
        parent = parent or self.root
        self.make_button(parent, "العودة إلى القائمة الرئيسية", self.show_home,
                         NAVY, 25).pack(pady=16)

    def show_objectives(self):
        self.clear()
        self.make_header("الأهداف التعليمية")
        card = self.make_card()
        tk.Label(card, text="بنهاية استخدام البرمجية يُتوقع أن تكون المتعلمة قادرة على:",
                 font=("Arial", 15, "bold"), bg=WHITE, fg=NAVY,
                 wraplength=650, justify="right").pack(anchor="e", pady=(8, 18))
        for i, objective in enumerate(OBJECTIVES, 1):
            tk.Label(card, text=f"{i}- {objective}", font=("Arial", 14),
                     bg=WHITE, fg=NAVY, anchor="e", justify="right",
                     wraplength=650).pack(fill="x", pady=10)
        self.add_back_button(card)

    def show_lesson(self, lesson_name):
        self.clear()
        self.make_header(f"درس {lesson_name}")
        card = self.make_card()
        lesson = LESSONS[lesson_name]
        tk.Label(card, text=f"درس {lesson_name}", font=("Arial", 23, "bold"),
                 bg=WHITE, fg=BLUE).pack(pady=(8, 22))
        for title, value in [
            ("التعريف", lesson["definition"]),
            ("مثال", lesson["example"]),
            ("توضيح", lesson["detail"]),
        ]:
            tk.Label(card, text=title, font=("Arial", 15, "bold"),
                     bg=WHITE, fg=NAVY).pack(anchor="e", pady=(10, 4))
            tk.Label(card, text=value, font=("Arial", 15), bg=LIGHT_BLUE,
                     fg=NAVY, padx=15, pady=13, wraplength=650,
                     justify="right", anchor="e").pack(fill="x")
        self.add_back_button(card)

    def start_quiz(self):
        self.question_index = 0
        self.score = 0
        self.show_question()

    def show_question(self):
        self.clear()
        self.make_header("اختبار الرياضيات")
        card = self.make_card()
        if self.question_index >= len(QUESTIONS):
            self.show_result()
            return

        question, choices, correct_index, feedback = QUESTIONS[self.question_index]
        tk.Label(card, text=f"السؤال {self.question_index + 1} من {len(QUESTIONS)}",
                 font=("Arial", 13, "bold"), bg=WHITE, fg=BLUE).pack(pady=(0, 15))
        tk.Label(card, text=question, font=("Arial", 20, "bold"),
                 bg=WHITE, fg=NAVY, wraplength=650).pack(pady=12)
        self.answer_var = tk.StringVar(value="")
        options = tk.Frame(card, bg=WHITE)
        options.pack(pady=10)
        for index, choice in enumerate(choices):
            tk.Radiobutton(
                options, text=choice, variable=self.answer_var, value=str(index),
                font=("Arial", 16), bg=WHITE, fg=NAVY,
                activebackground=WHITE, selectcolor=LIGHT_BLUE,
                padx=20, pady=8, anchor="e"
            ).pack(fill="x", pady=4)
        self.feedback_label = tk.Label(card, text="", font=("Arial", 12),
                                       bg=WHITE, fg=GREEN, wraplength=650)
        self.feedback_label.pack(pady=8)
        self.make_button(card, "تأكيد الإجابة", self.check_answer, GREEN, 18).pack(pady=10)
        tk.Label(card, text=f"الدرجة الحالية: {self.score}",
                 font=("Arial", 11), bg=WHITE, fg="#53657D").pack()

    def check_answer(self):
        selected = self.answer_var.get()
        if selected == "":
            messagebox.showwarning("تنبيه", "اختاري إجابة أولاً.")
            return

        question, choices, correct_index, feedback = QUESTIONS[self.question_index]
        if int(selected) == correct_index:
            self.score += 1
            self.feedback_label.config(text="إجابة صحيحة! أحسنتِ. " + feedback, fg=GREEN)
        else:
            self.feedback_label.config(
                text=f"ليست الإجابة الصحيحة. الإجابة الصحيحة: {choices[correct_index]}. {feedback}",
                fg=ORANGE
            )

        # منع تغيير الإجابة بعد التأكيد
        for widget in self.root.winfo_children():
            if isinstance(widget, tk.Frame):
                for child in widget.winfo_children():
                    if isinstance(child, tk.Frame):
                        for option in child.winfo_children():
                            if isinstance(option, tk.Radiobutton):
                                option.config(state="disabled")

        self.make_button(self.root.winfo_children()[-1], "السؤال التالي",
                         self.next_question, BLUE, 18).pack(pady=8)

    def next_question(self):
        self.question_index += 1
        self.show_question()

    def show_result(self):
        self.clear()
        self.make_header("نتيجة الاختبار")
        card = self.make_card()
        tk.Label(card, text="انتهى الاختبار!",
                 font=("Arial", 23, "bold"), bg=WHITE, fg=NAVY).pack(pady=15)
        tk.Label(card, text=f"{self.student_name}، درجتك هي",
                 font=("Arial", 15), bg=WHITE, fg=NAVY).pack(pady=8)
        tk.Label(card, text=f"{self.score} من {len(QUESTIONS)}",
                 font=("Arial", 30, "bold"), bg=LIGHT_BLUE, fg=BLUE,
                 padx=25, pady=15).pack(pady=12)
        if self.score == len(QUESTIONS):
            message = "ممتاز! إجاباتك كلها صحيحة."
        elif self.score >= 3:
            message = "أداء جيد. راجعي الأسئلة التي أخطأتِ فيها وواصلي التدريب."
        else:
            message = "لا بأس. راجعي الدروس ثم حاولي مرة أخرى."
        tk.Label(card, text=message, font=("Arial", 14), bg=WHITE,
                 fg=GREEN if self.score >= 3 else ORANGE,
                 wraplength=650).pack(pady=10)
        best = load_best_score()
        if self.score > best:
            if save_best_score(self.score):
                best = self.score
                tk.Label(card, text="تهانينا! تم حفظ أفضل نتيجة جديدة.",
                         font=("Arial", 12, "bold"), bg=WHITE, fg=GREEN).pack(pady=5)
        tk.Label(card, text=f"أفضل نتيجة محفوظة: {best} من {len(QUESTIONS)}",
                 font=("Arial", 12), bg=WHITE, fg=NAVY).pack(pady=5)
        self.make_button(card, "إعادة الاختبار", self.start_quiz, GREEN, 18).pack(pady=8)
        self.add_back_button(card)

    def show_about(self):
        self.clear()
        self.make_header("معلومات عن البرمجية")
        card = self.make_card()
        details = [
            "اسم المشروع: البرمجية التعليمية التفاعلية",
            "الفئة المستهدفة: الصف الرابع الابتدائي",
            "المحتوى: الجمع والطرح والضرب والقسمة",
            "لغة البرمجة: Python",
            "الوسيلة: واجهة رسومية واختبار قصير مع تغذية راجعة",
        ]
        for line in details:
            tk.Label(card, text=line, font=("Arial", 14), bg=WHITE,
                     fg=NAVY, anchor="e", justify="right").pack(fill="x", pady=10)
        self.add_back_button(card)


if __name__ == "__main__":
    root = tk.Tk()
    app = MathLearningApp(root)
    root.mainloop()
