import sys
import time
import math
import random

# نطاقات الحرارة لكل فصل (الحد الأدنى، الحد الأقصى)
SEASONS = {
    "winter": (0.0, 12.0),
    "spring": (8.0, 20.0),
    "summer": (20.0, 38.0),
    "autumn": (10.0, 22.0),
}

def main():
    # التحقق من إدخال الفصل كمعامل
    if len(sys.argv) < 2 or sys.argv[1].lower() not in SEASONS:
        print("Error: Please provide a valid season as a parameter.", file=sys.stderr)
        print("Usage: python environment.py <winter|spring|summer|autumn>", file=sys.stderr)
        sys.exit(1)

    season = sys.argv[1].lower()
    min_temp, max_temp = SEASONS[season]
    avg_temp = (min_temp + max_temp) / 2.0
    amplitude = (max_temp - min_temp) / 2.0

    slice_index = 0
    slices_per_day = 48  # 48 شريحة × 30 دقيقة = 24 ساعة (دورة كاملة في 48 ثانية)

    try:
        while True:
            # استخدام دالة sin لمحاكاة دورة الحرارة اليومية (الأدنى فجراً، الأعلى عصراً)
            angle = (2 * math.pi * (slice_index % slices_per_day) / slices_per_day) - (math.pi / 2)
            base_temp = avg_temp + amplitude * math.sin(angle)
            noise = random.uniform(-0.3, 0.3)  # تغير عشوائي بسيط
            current_temp = round(base_temp + noise, 2)

            print(current_temp, flush=True)  # flush=True مهم جداً للـ pipe!
            slice_index += 1
            time.sleep(1)
    except KeyboardInterrupt:
        pass

if __name__ == "__main__":
    main()
