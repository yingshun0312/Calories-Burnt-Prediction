import joblib   
import pandas as pd
import math

model = joblib.load("calorie_model.joblib") 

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
    return input_df, duration

def predict_calories():
    """ 기능1: 칼로리 예측"""
    input_df, duration = get_user_input()
    predicted_calories = model.predict(input_df)[0]
    print(f"\n예상 소모 칼로리: {predicted_calories:.1f} kcal")
    print(f"(분당 평균 소모량: {predicted_calories / duration:.1f} kcal/분)")
    return predicted_calories

def calculate_weight_loss_period(last_calories=None):
    """기능 2: 목표 체중까지 도달하기 위한 감량 기간 계산"""
    print("\n--- 목표 체중까지 도달하기 위한 감량 기간 계산 ---")
    if last_calories is not None:
        use_last = input(f"방금 예측한 1회 소모 칼로리({last_calories:.1f} kcal)를 사용할까요? (y/n): ").strip().lower()
        if use_last == "y":
            cal_per_session = last_calories
        else:
            cal_per_session = predict_calories()
    else:
        print("먼저 1회 운동 시 소모 칼로리를 예측합니다.")
        cal_per_session = predict_calories()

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

def main():
    print("=================================================")
    print(" 소모 칼로리 예측 및 다이어트 플래너 ")
    print("=================================================")

    while True:
        print("\n메뉴를 선택하세요:")
        print("1. 소모 칼로리 예측")
        print("2. 목표 체중까지 도달하기 위한 감량 기간 계산")
        print("0. 종료")

        choice = input("선택 >> ").strip()
        if choice == "1":
            last_calories = predict_calories()
        elif choice == "2":
            calculate_weight_loss_period(last_calories)
        elif choice == "0":
            print("프로그램을 종료합니다.")
            break
        else:
            print("올바른 번호를 입력해주세요.")

if __name__ == "__main__":
    main()