import random

def mock_ai_validation(sentence: str, word: str, difficulty_level: str):
    """
    ฟังก์ชันจำลองการตรวจจาก AI
    รับประโยค + คำศัพท์ + ระดับความยาก
    แล้วคืนค่าเป็น score, level, suggestion, corrected_sentence
    """
    # แกล้งสุ่มคะแนน 60 - 100
    score = random.randint(60, 100)

    # แกล้ง map level แบบง่าย ๆ จาก difficulty_level
    if difficulty_level == "easy":
        level = "Beginner"
    elif difficulty_level == "hard":
        level = "Advanced"
    else:
        level = "Intermediate"

    # ตรงนี้จะทำ corrected_sentence แบบง่าย ๆ ให้ประโยคขึ้นต้นด้วยตัวใหญ่
    corrected_sentence = sentence.capitalize()

    return {
        "score": score,
        "level": level,
        "suggestion": "Good job! Just a minor correction needed.",
        "corrected_sentence": corrected_sentence
    }
