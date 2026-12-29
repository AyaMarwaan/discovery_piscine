import sys

def main():
    # التحقق من إدخال حدي الراحة الحرارية
    if len(sys.argv) < 3:
        print("Error: Please provide min and max temperature thresholds.", file=sys.stderr)
        print("Usage: python environment.py spring | python expert_system.py <min_temp> <max_temp>", file=sys.stderr)
        sys.exit(1)

    try:
        min_thresh = float(sys.argv[1])
        max_thresh = float(sys.argv[2])
    except ValueError:
        print("Error: Thresholds must be numbers.", file=sys.stderr)
        sys.exit(1)

    indoor_temp = None
    ac_power = 0.0  # تتراكم بمقدار 0.5 لكل ثانية عند التدفئة أو التبريد

    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            outside_temp = float(line)
        except ValueError:
            continue

        # في البداية فقط: الحرارة الداخلية تساوي الخارجية
        if indoor_temp is None:
            indoor_temp = outside_temp

        # اتخاذ القرار (Inference Engine)
        if indoor_temp < min_thresh:
            status = "heating"
            ac_power = ac_power + 0.5 if ac_power >= 0 else 0.5
            indoor_temp += ac_power
        elif indoor_temp > max_thresh:
            status = "cooling"
            ac_power = ac_power - 0.5 if ac_power <= 0 else -0.5
            indoor_temp += ac_power
        else:
            status = "nothing"
            ac_power = 0.0
            # اقتراب تدريجي نحو الحرارة الخارجية بمقدار 0.25
            if indoor_temp < outside_temp:
                indoor_temp = min(indoor_temp + 0.25, outside_temp)
            elif indoor_temp > outside_temp:
                indoor_temp = max(indoor_temp - 0.25, outside_temp)

        indoor_temp = round(indoor_temp, 2)
        print(f"{outside_temp}\t{status}\t{indoor_temp}", flush=True)

if __name__ == "__main__":
    main()
