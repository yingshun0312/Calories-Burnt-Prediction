import joblib
import pandas as pd
import math

model = joblib.load("calorie_model.joblib")

FOOD_CALORIES = {
    "바나나 1개 (약 100g)": 90,
    "삼각김밥 1개": 180,
    "치킨 1조각": 250,
    "공기밥 1공기 (210g)": 300,
    "라면 1봉지": 500,
}

def get_user_input():
    print("사용자 입력을 받습니다.")
    while True:
        gender_str = input("성별을 입력하세요 (남/여): ").strip()
        if gender_str in {"남", "남성"}:
            gender = 0
            break
        elif gender_str in {"여", "여성"}:
            gender = 1
            break
        print("잘못된 입력입니다. '남' 또는 '여'를 입력해주세요.")

    age = float(input("나이를 입력하세요: "))
    height = float(input("키를 입력하세요 (cm): "))
    weight = float(input("체중을 입력하세요 (kg): "))
    duration = float(input("운동 시간을 입력하세요 (분): "))
    heart_rate = float(input("심박수를 입력하세요 (bpm): "))
    body_temp = float(input("운동 후 체온을 입력하세요 (°C): "))

    input_df = pd.DataFrame([{
        "Gender": gender,
        "Age": age,
        "Height": height,
        "Weight": weight,
        "Duration": duration,
        "Heart_Rate": heart_rate,
        "Body_Temp": body_temp
    }])
    return input_df, age, duration, heart_rate

def predict_calories():
    """기능 1: 소모 칼로리 예측"""
    input_df, age, duration, heart_rate = get_user_input()
    predicted_calories = model.predict(input_df)[0]
    print(f"\n예상 소모 칼로리: {predicted_calories:.1f} kcal")
    print(f"(분당 평균 소모량: {predicted_calories / duration:.1f} kcal/분)")
    return {
        "calories": predicted_calories,
        "age": age,
        "duration": duration,
        "heart_rate": heart_rate
    }

def calculate_weight_loss_period(last_result=None):
    """기능 2: 목표 체중까지 도달하기 위한 감량 기간 계산"""
    print("\n--- 목표 체중까지 도달하기 위한 감량 기간 계산 ---")
    if last_result is not None:
        use_last = input(
            f"방금 예측한 1회 소모 칼로리({last_result['calories']:.1f} kcal)를 사용할까요? (y/n): "
        ).strip().lower()
        if use_last == "y":
            result = last_result
        else:
            result = predict_calories()
    else:
        print("먼저 1회 운동 시 소모 칼로리를 예측합니다.")
        result = predict_calories()

    cal_per_session = result["calories"]
    target_kg = float(input("목표 감량 체중을 입력하세요 (kg, 예: 3): "))
    sessions_per_week = float(input("주당 운동 횟수를 입력하세요 (회, 예: 3): "))

    total_kcal_needed = target_kg * 7700
    total_sessions = math.ceil(total_kcal_needed / cal_per_session)
    weeks_needed = total_sessions / sessions_per_week
    days_needed = math.ceil(weeks_needed * 7)

    print("\n[다이어트 플래너 결과]")
    print(f"- 목표 감량 체중: {target_kg} kg (총 필요 소모량: {total_kcal_needed:,.0f} kcal)")
    print(f"- 필요 총 운동 횟수: 약 {total_sessions}회")
    print(f"- 예상 소요 기간: 약 {weeks_needed:.1f}주 (약 {days_needed}일)")
    return result

def food_conversion_and_feedback(last_result=None):
    """기능 3: 소모 칼로리 환산 및 운동 피드백"""
    print("\n--- 칼로리 환산 및 운동 강도 피드백 ---")
    if last_result is not None:
        use_last = input(
            f"방금 예측한 운동 기록({last_result['calories']:.1f} kcal)을 분석할까요? (y/n): "
        ).strip().lower()
        if use_last == "y":
            result = last_result
        else:
            result = predict_calories()
    else:
        print("먼저 운동 소모 칼로리를 예측합니다.")
        result = predict_calories()

    calories = result["calories"]
    age = result["age"]
    duration = result["duration"]
    heart_rate = result["heart_rate"]

    # 음식 칼로리 환산
    print(f"\n[음식으로 환산 결과] 소모한 {calories:.1f} kcal는 아래와 같습니다:")
    for food, kcal in FOOD_CALORIES.items():
        amount = calories / kcal
        print(f"- {food} ({kcal} kcal): 약 {amount:.2f}개 분량")

    # 운동 강도 분석
    max_hr = max(220 - age, 1)
    hr_ratio = (heart_rate / max_hr) * 100
    kcal_per_min = calories / duration

    if hr_ratio < 50:
        intensity = "매우 낮음"
        feedback = "가벼운 회복 운동 수준입니다. 체지방 감량이 목표라면 속도를 높이거나 운동 시간을 늘려보세요."
    elif hr_ratio < 65:
        intensity = "저강도"
        feedback = "부담 없이 오래 지속하기 좋은 강도입니다. 40분 이상 꾸준히 진행하면 체지방 연소에 효과적입니다."
    elif hr_ratio < 80:
        intensity = "중강도"
        feedback = "다이어트와 심폐지구력 향상에 가장 이상적인 강도입니다. 현재 페이스를 잘 유지하세요."
    else:
        intensity = "고강도"
        feedback = "짧은 시간에 많은 에너지를 태우는 고강도 운동입니다. 충분한 수분 섭취와 쿨다운 스트레칭을 꼭 챙기세요."

    print("\n[운동 강도 판정 및 맞춤 피드백]")
    print(f"- 분당 소모 칼로리: {kcal_per_min:.1f} kcal/분")
    print(f"- 최대 심박수 대비 강도: {hr_ratio:.1f}% (추정 최대 심박수: {max_hr:.0f} bpm)")
    print(f"- 운동 강도 판정: {intensity}")
    print(f"- 피드백: {feedback}")
    return result

def main():
    print("=================================================")
    print(" 소모 칼로리 예측 및 다이어트 플래너 ")
    print("=================================================")

    last_result = None

    while True:
        print("\n메뉴를 선택하세요:")
        print("1. 소모 칼로리 예측")
        print("2. 목표 체중까지 도달하기 위한 감량 기간 계산")
        print("3. 음식 환산 및 운동 강도 피드백")
        print("0. 종료")

        choice = input("선택 >> ").strip()
        if choice == "1":
            last_result = predict_calories()
        elif choice == "2":
            last_result = calculate_weight_loss_period(last_result)
        elif choice == "3":
            last_result = food_conversion_and_feedback(last_result)
        elif choice == "0":
            print("프로그램을 종료합니다.")
            break
        else:
            print("올바른 번호를 입력해주세요.")

if __name__ == "__main__":
    main()