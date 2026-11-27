import joblib   
import pandas as pd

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

def main():
    print("=================================================")
    print(" 소모 칼로리 예측 및 다이어트 플래너 ")
    print("=================================================")

    while True:
        print("\n메뉴를 선택하세요:")
        print("1. 칼로리 예측")
        print("2. 종료")

        choice = input("선택 >> ").strip()
        if choice == "1":
            predict_calories()
        elif choice == "2":
            print("프로그램을 종료합니다.")
            break
        else:
            print("올바른 번호를 입력해주세요.")  

if __name__ == "__main__":
    main()