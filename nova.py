import json
import os
import ast
import operator
from datetime import datetime

NOTES = "nova_notes.json"
TASKS = "nova_tasks.json"
HISTORY = "nova_history.json"

def load_file(filename, default):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return default

def save_file(filename, data):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def chat():
    print("\nNOVA CHAT — লিখো 'back' ফিরতে")
    while True:
        msg = input("You: ").strip()
        if msg.lower() == "back":
            break

        low = msg.lower()
        if "তোমার নাম" in msg or "your name" in low:
            reply = "আমার নাম NOVA AI!"
        elif "কেমন আছ" in msg:
            reply = "আমি ভালো আছি! তুমি কেমন আছ?"
        elif "হ্যালো" in msg or "hello" in low or "hi" == low:
            reply = "হ্যালো! NOVA AI-তে স্বাগতম।"
        elif "ধন্যবাদ" in msg or "thank" in low:
            reply = "তোমাকে স্বাগতম!"
        elif "তোমাকে কে বানিয়েছে" in msg:
            reply = "আমাকে Python দিয়ে তৈরি করা হয়েছে।"
        else:
            reply = "আমি এখনো শিখছি। অন্যভাবে প্রশ্ন করো!"
        print("NOVA:", reply)

        history = load_file(HISTORY, [])
        history.append({"you": msg, "nova": reply})
        save_file(HISTORY, history)

def calculator():
    print("\nCALCULATOR — যেমন 12+5 লিখো")
    print("ফিরতে back লিখো")
    ops = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.Mod: operator.mod
    }

    def calculate(node):
        if isinstance(node, ast.Expression):
            return calculate(node.body)
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in ops:
            a = calculate(node.left)
            b = calculate(node.right)
            if isinstance(node.op, ast.Pow) and abs(b) > 10:
                raise ValueError("ঘাত খুব বড়")
            return ops[type(node.op)](a, b)
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
            value = calculate(node.operand)
            return value if isinstance(node.op, ast.UAdd) else -value
        raise ValueError("এই হিসাবটি গ্রহণযোগ্য নয়")

    while True:
        expr = input("হিসাব: ").strip()
        if expr.lower() == "back":
            break
        try:
            tree = ast.parse(expr, mode="eval")
            print("উত্তর:", calculate(tree))
        except Exception:
            print("ভুল হিসাব! আবার চেষ্টা করো।")

def notes_manager():
    data = load_file(NOTES, [])
    if isinstance(data, dict):
        data = data.get("notes", [])

    while True:
        print("\n1. নোট লিখুন  2. নোট দেখুন  3. নোট খুঁজুন  0. ফিরে যান")
        choice = input("নির্বাচন: ")

        if choice == "1":
            note = input("নোট লিখুন: ")
            data.append(note)
            save_file(NOTES, data)
            print("নোট সেভ হয়েছে!")
        elif choice == "2":
            for i, note in enumerate(data, 1):
                print(i, note)
            if not data:
                print("কোনো নোট নেই।")
        elif choice == "3":
            word = input("যে শব্দ খুঁজবে: ").lower()
            for note in data:
                if word in str(note).lower():
                    print(note)
        elif choice == "0":
            break

def task_manager():
    tasks = load_file(TASKS, [])
    while True:
        print("\n1. কাজ যোগ  2. কাজ দেখুন  3. কাজ সম্পন্ন  0. ফিরে যান")
        choice = input("নির্বাচন: ")
        if choice == "1":
            task = input("কাজের নাম: ")
            tasks.append({"name": task, "done": False})
            save_file(TASKS, tasks)
            print("কাজ যোগ হয়েছে!")
        elif choice == "2":
            for i, task in enumerate(tasks, 1):
                status = "শেষ" if task["done"] else "বাকি"
                print(i, task["name"], "-", status)
        elif choice == "3":
            try:
                n = int(input("কোন নম্বরের কাজ শেষ? "))
                tasks[n-1]["done"] = True
                save_file(TASKS, tasks)
                print("কাজ সম্পন্ন হয়েছে!")
            except:
                print("সঠিক নম্বর দাও।")
        elif choice == "0":
            break

def study():
    lessons = {
        "python": "Python একটি জনপ্রিয় প্রোগ্রামিং ভাষা।",
        "computer": "কম্পিউটার তথ্য গ্রহণ, প্রক্রিয়া ও ফলাফল দেখায়।",
        "internet": "ইন্টারনেট হলো বিশ্বব্যাপী সংযুক্ত নেটওয়ার্ক।",
        "পাইথন": "Python একটি জনপ্রিয় প্রোগ্রামিং ভাষা।",
        "কম্পিউটার": "কম্পিউটার তথ্য গ্রহণ, প্রক্রিয়া ও ফলাফল দেখায়।"
    }
    print("\nপাঠের নাম লেখো, ফিরতে back")
    while True:
        topic = input("বিষয়: ").strip().lower()
        if topic == "back":
            break
        print(lessons.get(topic, "এই পাঠটি এখনো যোগ করা হয়নি।"))

def dictionary():
    words = {
        "apple": "আপেল",
        "book": "বই",
        "water": "পানি",
        "school": "বিদ্যালয়",
        "computer": "কম্পিউটার",
        "ভালো": "Good",
        "পানি": "Water",
        "বই": "Book"
    }
    word = input("শব্দ লিখো: ").strip().lower()
    print("অর্থ:", words.get(word, "এই শব্দটি ডিকশনারিতে নেই।"))

def security():
    print("\nCYBER SAFETY TIPS")
    print("1. কাউকে OTP বা পাসওয়ার্ড দেবে না।")
    print("2. অচেনা লিংকে ক্লিক করবে না।")
    print("3. অ্যাপ শুধু বিশ্বস্ত উৎস থেকে নেবে।")
    print("4. সব অ্যাকাউন্টে শক্তিশালী পাসওয়ার্ড ব্যবহার করবে।")
    print("5. দুই ধাপের নিরাপত্তা চালু রাখবে।")

def show_history():
    history = load_file(HISTORY, [])
    print("\nCHAT HISTORY")
    for item in history[-20:]:
        print("You:", item["you"])
        print("NOVA:", item["nova"])
    if not history:
        print("এখনো কোনো চ্যাট নেই।")

def main():
    print("=" * 35)
    print("       NOVA AI VERSION 2.0")
    print("=" * 35)

    while True:
        print("""
1. Chat with NOVA
2. Calculator
3. Notes Manager
4. Task Manager
5. Study Assistant
6. Dictionary
7. Date and Time
8. Cyber Safety
9. Chat History
0. Exit
""")
        choice = input("তোমার নির্বাচন: ").strip()

        if choice == "1":
            chat()
        elif choice == "2":
            calculator()
        elif choice == "3":
            notes_manager()
        elif choice == "4":
            task_manager()
        elif choice == "5":
            study()
        elif choice == "6":
            dictionary()
        elif choice == "7":
            print(datetime.now().strftime("%d-%m-%Y  %I:%M:%S %p"))
        elif choice == "8":
            security()
        elif choice == "9":
            show_history()
        elif choice == "0":
            print("NOVA AI বন্ধ হচ্ছে। আবার দেখা হবে!")
            break
        else:
            print("ভুল নির্বাচন! আবার চেষ্টা করো।")

if __name__ == "__main__":
    main()

